"""Event-driven Pairs Trading backtest (PAIRS_TRADING.md Sections 10-17, 23-24).

Timing: decisions use data through the close of day t; orders fill at the open of day t+1 (with
half-spread, slippage, square-root impact and a participation cap); P&L accrues from the fill.
Walk-forward: pairs and their parameters are formed on the `formation_days` before each trading
window and frozen for `trading_days`; positions are closed at the window end.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from arbbot.common.config import CostScenario
from arbbot.common.ledger import Ledger
from arbbot.common.marketdata import MarketData
from arbbot.pairs import stats
from arbbot.pairs.config import PairsParams
from arbbot.pairs.discovery import discover


@dataclass
class PairState:
    y: str
    x: str
    window: int
    alpha: float
    beta: float
    sd_form: float
    half_life: float
    hist: list  # static-hedge spread history (formation + live)
    live_hist: list  # spread used for z-scores in the selected hedge mode
    kalman: stats.KalmanHedge | None = None
    pos: int = 0
    sy: float = 0.0
    sx: float = 0.0
    entry_idx: int = -1
    entry_date: object = None
    entry_z: float = 0.0
    trade_pnl: float = 0.0
    trade_cost: float = 0.0
    blocked: bool = False
    pending: str | None = None  # "enter+1", "enter-1", or an exit reason
    exit_reason: str | None = None
    ref_y: float = 0.0
    ref_x: float = 0.0
    live_beta: float = 0.0
    daily: dict = field(default_factory=dict)

    @property
    def key(self):
        return f"{self.y}/{self.x}"


def _betas(md: MarketData, sl: slice) -> pd.Series:
    r = np.log(md.closes.iloc[sl]).diff().iloc[1:]
    m = md.market.iloc[sl].iloc[1:]
    v = m.var()
    return r.apply(lambda c: c.cov(m) / v if v > 0 else 1.0)


def backtest(md: MarketData, p: PairsParams, costs: CostScenario, capital: float, start, end,
             min_price: float, min_dollar_volume: float, regime: pd.Series | None = None,
             cache: dict | None = None) -> dict:
    idx = md.closes.index
    i0 = int(idx.searchsorted(pd.Timestamp(start)))
    i1 = int(idx.searchsorted(pd.Timestamp(end), side="right")) - 1
    if i0 - p.formation_days < 0:
        raise ValueError(f"not enough history before {start} for formation_days={p.formation_days}")
    if i1 <= i0:
        raise ValueError("empty backtest period")
    led = Ledger(capital, costs, max_participation=p.max_participation)
    rt_cost = 2 * (costs.half_spread_bps + costs.slippage_bps) / 1e4  # per $ gross, open + close
    cache = {} if cache is None else cache
    pairs: dict[str, PairState] = {}
    windows, trades, equity, gross, net, beta_exp, traded, sector_net = [], [], {}, {}, {}, {}, {}, {}
    pair_daily: dict[str, dict] = {}
    betas = pd.Series(dtype=float)
    win_no = -1
    win_end = i0 - 1
    equity[idx[i0 - 1]] = capital

    def form(t_end: int):
        nonlocal win_no, betas
        win_no += 1
        sl = slice(t_end - p.formation_days + 1, t_end + 1)
        key = (idx[t_end], p.formation_days, p.group_by, p.min_return_corr, p.coint_pvalue, p.fdr, p.fdr_q,
               p.half_life_min, p.half_life_max, p.max_beta_instability, p.min_edge_cost_ratio,
               p.tradability_move_z, p.max_pairs, p.max_pairs_per_stock, round(rt_cost, 8))
        if key not in cache:
            cache[key] = discover(md.closes.iloc[sl], md.volumes.iloc[sl], md.info, p, rt_cost, min_price, min_dollar_volume)
        cand, counts = cache[key]
        betas = _betas(md, sl)
        sel = cand[cand.get("selected", False) == True] if len(cand) else cand  # noqa: E712
        windows.append({"window": win_no, "formation_start": str(idx[sl.start].date()),
                        "formation_end": str(idx[t_end].date()), "counts": counts,
                        "selected": [f"{r.y}/{r.x}" for r in sel.itertuples()],
                        "selected_stats": sel.drop(columns=["selected"], errors="ignore").to_dict("records"),
                        "stage_failed": cand["stage_failed"].fillna("passed").value_counts().to_dict() if len(cand) else {}})
        logp = np.log(md.closes.iloc[sl])
        for r in sel.itertuples():
            s = (logp[r.y] - r.alpha - r.beta * logp[r.x]).values
            st = PairState(r.y, r.x, win_no, r.alpha, r.beta, r.spread_sd, r.half_life, list(s), list(s), live_beta=r.beta)
            if p.hedge == "kalman":
                resid_var = float(np.var(s, ddof=1))
                st.kalman = stats.KalmanHedge(r.alpha, r.beta, resid_var, p.kalman_delta, logp[r.x].values)
                st.live_hist = []
                for yy, xx in zip(logp[r.y].values, logp[r.x].values):
                    e, S = st.kalman.update(xx, yy)
                    st.live_hist.append(e / math.sqrt(S))
            pairs[f"{st.key}#{win_no}"] = st

    form(i0 - 1)
    win_end = min(i0 + p.trading_days - 1, i1)

    for t in range(i0, i1 + 1):
        d = idx[t]
        o, c = md.opens.iloc[t], md.ffclose.iloc[t]
        adv = md.adv.iloc[t - 1]
        eq_prev = equity[idx[t - 1]]
        traded_today = 0.0
        # 1) Fill orders decided at yesterday's close, at today's open.
        for k, st in list(pairs.items()):
            if not st.pending:
                continue
            oy, ox = o.get(st.y), o.get(st.x)
            if not (np.isfinite(oy) and np.isfinite(ox)):
                continue  # no open price today: keep the order pending
            if st.pending.startswith("enter"):
                sign = int(st.pending[5:])
                g = p.pair_gross_alloc * eq_prev
                if led.gross(dict(md.ffclose.iloc[t - 1])) + g > p.max_gross_leverage * eq_prev:
                    st.pending = None
                    continue
                b = abs(st.live_beta)
                qy, qx = sign * g / (1 + b) / oy, -sign * g * b / (1 + b) / ox
                # Short leg first: if it cannot be borrowed, the long leg is not opened (no naked leg).
                legs = [(st.x, qx, ox), (st.y, qy, oy)] if qx < 0 else [(st.y, qy, oy), (st.x, qx, ox)]
                f1 = led.trade(d, legs[0][0], legs[0][1], legs[0][2], adv.get(legs[0][0]), tag=k)
                if f1 is None:
                    st.pending = None
                    continue
                f2 = led.trade(d, legs[1][0], legs[1][1], legs[1][2], adv.get(legs[1][0]), tag=k)
                if f2 is None:
                    led.trade(d, f1.symbol, -f1.shares, f1.price, adv.get(f1.symbol), tag=k + ":unwind")
                    st.pending = None
                    continue
                fills = {f1.symbol: f1, f2.symbol: f2}
                st.sy, st.sx = fills[st.y].shares, fills[st.x].shares
                st.pos, st.entry_idx, st.entry_date = sign, t, d
                st.trade_pnl, st.trade_cost = 0.0, f1.cost + f2.cost
                st.ref_y, st.ref_x = oy, ox
                traded_today += abs(f1.notional) + abs(f2.notional)
                st.daily[d] = st.daily.get(d, 0.0) - (f1.cost + f2.cost)
            else:
                fy = led.trade(d, st.y, -st.sy, oy, None, tag=k)
                fx = led.trade(d, st.x, -st.sx, ox, None, tag=k)
                pnl_fill = st.sy * (oy - st.ref_y) + st.sx * (ox - st.ref_x)
                cost = (fy.cost if fy else 0) + (fx.cost if fx else 0)
                st.trade_pnl += pnl_fill
                st.trade_cost += cost
                st.daily[d] = st.daily.get(d, 0.0) + pnl_fill - cost
                traded_today += abs(st.sy * oy) + abs(st.sx * ox)
                trades.append({"pair": st.key, "window": st.window, "side": "long_spread" if st.pos > 0 else "short_spread",
                               "entry_date": str(st.entry_date.date()), "exit_date": str(d.date()),
                               "holding_days": t - st.entry_idx, "entry_z": st.entry_z, "exit_reason": st.pending,
                               "gross_pnl": st.trade_pnl, "costs": st.trade_cost, "pnl": st.trade_pnl - st.trade_cost,
                               "beta": st.live_beta})
                st.pos, st.sy, st.sx = 0, 0.0, 0.0
                if st.pending in ("stop", "breakdown"):
                    st.blocked = True
            st.pending = None
        # 2) Mark to market at the close, accrue borrow.
        cd = dict(c)
        fee = led.accrue_borrow(cd)
        for k, st in pairs.items():
            if st.pos:
                pnl = st.sy * (c[st.y] - st.ref_y) + st.sx * (c[st.x] - st.ref_x)
                b = -st.sx * c[st.x] * led.borrow_bps(st.x) / 1e4 / 252 if st.sx < 0 else -st.sy * c[st.y] * led.borrow_bps(st.y) / 1e4 / 252
                st.trade_pnl += pnl
                st.trade_cost += b
                st.daily[d] = st.daily.get(d, 0.0) + pnl - b
                st.ref_y, st.ref_x = c[st.y], c[st.x]
        equity[d] = led.equity(cd)
        gross[d], net[d], traded[d] = led.gross(cd), led.net(cd), traded_today
        beta_exp[d] = sum(q * cd[s] * betas.get(s, 1.0) for s, q in led.pos.items()) / equity[d]
        sec = {}
        for s, q in led.pos.items():
            sec[md.info.at[s, "sector"]] = sec.get(md.info.at[s, "sector"], 0.0) + q * cd[s]
        sector_net[d] = max((abs(v) for v in sec.values()), default=0.0) / equity[d]
        # 3) Signals at the close of t.
        last_day = t >= i1 - 1  # decide the final exit one day early so it fills at the last open
        end_window = t == win_end
        stressed = regime is not None and regime.get(d) == "stressed"
        check_breakdown = (t - i0) % p.breakdown_check_days == 0
        lc = np.log(md.closes.iloc[t])
        for k, st in pairs.items():
            if st.window != win_no and not st.pos:
                continue
            ly, lx = lc.get(st.y), lc.get(st.x)
            if not (np.isfinite(ly) and np.isfinite(lx)):
                continue
            s_static = ly - st.alpha - st.beta * lx
            st.hist.append(s_static)
            if p.hedge == "ols":
                st.live_hist.append(s_static)
                w = np.array(st.live_hist[-p.zscore_window:])
                z = (w[-1] - w.mean()) / w.std(ddof=1) if w.std(ddof=1) > 0 else 0.0
                st.live_beta = st.beta
            elif p.hedge == "rolling":
                ry = np.log(md.closes[st.y].iloc[t - p.rolling_window + 1:t + 1]).values
                rx = np.log(md.closes[st.x].iloc[t - p.rolling_window + 1:t + 1]).values
                ok = np.isfinite(ry) & np.isfinite(rx)
                a_, b_ = stats.ols(ry[ok], rx[ok])
                st.live_hist.append(ly - a_ - b_ * lx)
                w = np.array(st.live_hist[-p.zscore_window:])
                z = (w[-1] - w.mean()) / w.std(ddof=1) if w.std(ddof=1) > 0 else 0.0
                st.live_beta = b_ if b_ > 0 else st.live_beta
            else:
                e, S = st.kalman.update(lx, ly)
                z = e / math.sqrt(S)
                st.live_hist.append(z)
                st.live_beta = st.kalman.theta[1] if st.kalman.theta[1] > 0 else st.live_beta
            if st.pending:
                continue
            if st.pos:
                held = t - st.entry_idx
                if last_day or end_window:
                    st.pending = "phase_end" if last_day else "window_end"
                elif abs(z) >= p.stop_z:
                    st.pending = "stop"
                elif abs(z) <= p.exit_z or (st.pos > 0 and z >= -p.exit_z) or (st.pos < 0 and z <= p.exit_z):
                    st.pending = "exit"
                elif held >= p.max_hold_halflives * st.half_life:
                    st.pending = "time_stop"
                elif check_breakdown and stats.adf_p(np.array(st.hist[-p.breakdown_window:])) > p.breakdown_pvalue:
                    st.pending = "breakdown"
            elif not (st.blocked or last_day or end_window or stressed or st.window != win_no):
                if check_breakdown and stats.adf_p(np.array(st.hist[-p.breakdown_window:])) > p.breakdown_pvalue:
                    st.blocked = True
                    continue
                cur_sd = np.std(st.hist[-p.zscore_window:], ddof=1)
                if cur_sd > p.vol_filter_mult * st.sd_form or abs(z) >= p.stop_z:
                    continue
                if z <= -p.entry_z:
                    st.pending, st.entry_z = "enter+1", z
                elif z >= p.entry_z:
                    st.pending, st.entry_z = "enter-1", z
        if end_window and t < i1 - 1:
            for k, st in list(pairs.items()):
                if not st.pos and not st.pending:
                    pair_daily.setdefault(k, {}).update(st.daily)
                    del pairs[k]
            form(t)
            win_end = min(t + p.trading_days, i1)
    for k, st in pairs.items():
        pair_daily.setdefault(k, {}).update(st.daily)
    led.reconcile(dict(md.ffclose.iloc[i1]))
    eq = pd.Series(equity).sort_index()
    return {"equity": eq, "trades": pd.DataFrame(trades), "gross": pd.Series(gross), "net": pd.Series(net),
            "beta_exposure": pd.Series(beta_exp), "max_sector_net": pd.Series(sector_net), "traded": pd.Series(traded),
            "windows": windows, "pair_daily": pair_daily, "trading_costs": led.trading_costs,
            "borrow_costs": led.borrow_costs, "rejected": led.rejected, "open_positions": dict(led.pos)}
