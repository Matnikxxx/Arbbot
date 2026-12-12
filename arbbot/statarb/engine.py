"""Event-driven multi-stock statistical arbitrage backtest (STATISTICAL_ARBITRAGE.md Sections 13-28).

At each rebalance close t: fit the factor model on the trailing `estimation_window` of returns
(stocks with complete data in the window only), compute residual s-scores, build a neutral target
book, move a fraction `adjust_rate` toward it, and fill the trades at the open of t+1.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from arbbot.common.config import CostScenario
from arbbot.common.ledger import Ledger
from arbbot.common.marketdata import MarketData
from arbbot.statarb import factors, portfolio
from arbbot.statarb.config import StatArbParams


def backtest(md: MarketData, p: StatArbParams, costs: CostScenario, capital: float, start, end,
             min_price: float, min_dollar_volume: float) -> dict:
    idx = md.closes.index
    i0 = int(idx.searchsorted(pd.Timestamp(start)))
    i1 = int(idx.searchsorted(pd.Timestamp(end), side="right")) - 1
    if i0 - p.estimation_window - 1 < 0:
        raise ValueError(f"not enough history before {start} for estimation_window={p.estimation_window}")
    logr = np.log(md.closes).diff()
    led = Ledger(capital, costs, max_participation=p.max_participation)
    sectors_all = md.info["sector"].reindex(md.closes.columns).fillna("Unknown").values
    equity, gross, net, traded, beta_exp, fac_exp, sec_exp, npos = {}, {}, {}, {}, {}, {}, {}, {}
    k_used, n_valid = {}, {}
    episodes, open_ep = [], {}
    ref = {}
    pending: dict[str, float] = {}
    equity[idx[i0 - 1]] = capital
    last_snapshot = None
    for t in range(i0, i1 + 1):
        d = idx[t]
        o, c = md.opens.iloc[t], md.ffclose.iloc[t]
        adv = md.adv.iloc[t - 1]
        tt = 0.0
        # 1) Fill yesterday's orders at today's open.
        for s, q in list(pending.items()):
            px = o.get(s)
            if not np.isfinite(px):
                continue
            before = led.pos.get(s, 0.0)
            f = led.trade(d, s, q, px, adv.get(s))
            del pending[s]
            if f is None:
                continue
            tt += abs(f.notional)
            # Episode accounting per stock (open -> flat or flip).
            if s in open_ep:
                open_ep[s]["pnl"] += before * (px - ref[s]) - f.cost
            after = led.pos.get(s, 0.0)
            if s in open_ep and (abs(after) < 1e-9 or np.sign(after) != np.sign(before)):
                e = open_ep.pop(s)
                e.update(exit_date=str(d.date()), holding_days=t - e.pop("i"))
                episodes.append(e)
            if abs(after) > 1e-9 and s not in open_ep:
                open_ep[s] = {"symbol": s, "side": "long" if after > 0 else "short", "entry_date": str(d.date()),
                              "i": t, "pnl": -f.cost if abs(before) < 1e-9 else 0.0}
            ref[s] = px
        # 2) Close: mark, borrow.
        cd = dict(c)
        fee_by = {s: -q * cd[s] * led.borrow_bps(s) / 1e4 / 252 for s, q in led.pos.items() if q < 0}
        led.accrue_borrow(cd)
        for s, q in led.pos.items():
            if s in open_ep:
                open_ep[s]["pnl"] += q * (cd[s] - ref[s]) - fee_by.get(s, 0.0)
            ref[s] = cd[s]
        eq = led.equity(cd)
        equity[d], gross[d], net[d], traded[d] = eq, led.gross(cd), led.net(cd), tt
        npos[d] = len(led.pos)
        # 3) Rebalance decision at the close.
        last_day = t >= i1 - 1
        if last_day:
            if t == i1 - 1:
                for s, q in led.pos.items():
                    pending[s] = -q
            continue
        if (t - i0) % p.rebalance_days:
            continue
        win = logr.iloc[t - p.estimation_window + 1:t + 1]
        cols = win.columns[win.notna().all().values]
        lastc = md.closes.iloc[t]
        dv = (md.closes * md.volumes).iloc[t - 62:t + 1].mean()
        cols = [s for s in cols if lastc[s] >= min_price and dv.get(s, 0) >= min_dollar_volume]
        if len(cols) < 10:
            continue
        R = win[cols].values
        sec = md.info["sector"].reindex(cols).fillna("Unknown").values
        if p.model == "pca":
            fm = factors.pca_model(R, p.factor_rule, p.n_factors)
        else:
            fm = factors.sector_model(R, sec)
        sc = factors.s_scores(fm["E"], p.residual_window)
        valid = (sc["b"] > 0) & (sc["b"] < p.max_ar_coef) & np.isfinite(sc["s"])
        raw = portfolio.raw_weights(sc["s"], valid, p.dead_band, p.clip_s,
                                    sc["resid_vol"] if p.sizing == "inverse_vol" else None)
        mb = factors.market_betas(R)
        kinds = list(p.neutralize)
        B = fm["B"] if p.model == "pca" else np.column_stack([mb])
        C = portfolio.constraints(len(cols), kinds, B, sec)
        w = portfolio.build(raw, C, p.gross_target, p.max_weight) if np.abs(raw).sum() > 0 else np.zeros(len(cols))
        if p.vol_target and np.abs(w).sum() > 0:
            w = w * portfolio.vol_scale(w, B, fm["F"], fm["E"], p.vol_target, p.max_gross)
        k_used[d], n_valid[d] = fm["k"], int(valid.sum())
        target = pd.Series(w, index=cols)
        cur = pd.Series({s: q * cd[s] / eq for s, q in led.pos.items()})
        allsyms = target.index.union(cur.index)
        tgt = target.reindex(allsyms).fillna(0.0)
        cw = cur.reindex(allsyms).fillna(0.0)
        new = cw + p.adjust_rate * (tgt - cw)
        new[(tgt == 0) & (cw.abs() < 4 * p.min_trade_weight)] = 0.0  # finish closing small residual positions
        dw = new - cw
        for s, x in dw.items():
            if abs(x) >= p.min_trade_weight or (new[s] == 0 and cw[s] != 0):
                pending[s] = x * eq / cd[s] if new[s] != 0 else -led.pos.get(s, 0.0)
        # Ex-ante exposures of the post-trade book (measured with estimated betas).
        wb = new.reindex(cols).fillna(0.0).values
        beta_exp[d] = float(wb @ mb)
        fac_exp[d] = float(np.abs(B.T @ wb).max()) if B is not None else 0.0
        sec_exp[d] = float(max(abs(wb[sec == g].sum()) for g in np.unique(sec)))
        last_snapshot = {"date": str(d.date()), "weights": target[target != 0].round(5).to_dict(),
                         "s_scores": dict(zip(cols, np.round(np.nan_to_num(sc["s"]), 3).tolist())),
                         "k": int(fm["k"])}
    led.reconcile(dict(md.ffclose.iloc[i1]))
    return {"equity": pd.Series(equity).sort_index(), "trades": pd.DataFrame(episodes), "gross": pd.Series(gross),
            "net": pd.Series(net), "traded": pd.Series(traded), "beta_exposure": pd.Series(beta_exp),
            "max_factor_exposure": pd.Series(fac_exp), "max_sector_net": pd.Series(sec_exp),
            "positions": pd.Series(npos), "k_used": pd.Series(k_used), "n_valid": pd.Series(n_valid),
            "trading_costs": led.trading_costs, "borrow_costs": led.borrow_costs, "rejected": led.rejected,
            "open_positions": dict(led.pos), "snapshot": last_snapshot}
