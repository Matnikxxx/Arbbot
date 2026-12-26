"""Silver Bullet backtest (research/ICT/02_SILVER_BULLET). [Experimental]

Variants (each a separate trial):
- strict: sweep of the reference range inside the window -> close back inside -> MSS (close beyond
  the last confirmed k-swing) with a displacement candle -> first FVG -> limit at the FVG near edge.
- simple: first FVG in the window whose middle candle is a displacement candle; stop beyond candle 1.
Both: stop beyond the sweep extreme (strict) or candle 1 (simple); target = opposite side of the
reference range; one trade per window; order expires at window end; time exit at `exit` NY.

Fill and exit conventions (COMMON_DEFINITIONS §14): the limit fills only if a later bar trades
through it; the fill bar is checked against the stop (not the target); afterwards the stop is checked
before the target in every bar. Signals use BID candles; costs add the measured spread.

Shorts are handled by mirroring prices (negate and swap high/low), so one code path serves both.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from arbbot.ict import detect


@dataclass(frozen=True)
class SBParams:
    window: tuple[str, str]       # NY window, e.g. ("10:00", "11:00")
    ref: tuple[str, str]          # reference range, e.g. ("09:00", "10:00") (R1 convention)
    exit: str                     # time exit (NY), e.g. "16:00"
    variant: str                  # "strict" | "simple"
    k_swing: int = 2
    atr_n: int = 20               # R1 values (repository choice, not ICT)
    k_disp: float = 1.5
    rho: float = 0.70
    fvg_after_mss: int = 3        # FVG may complete up to this many bars after the MSS bar
    rr_min: float = 2.0
    min_ref_bars: int = 45


def _setup_long(o, h, l, c, a, ws, we, rl, rh, p: SBParams):
    """Return (order_bar, entry, stop, zone_lo) for the first long setup in [ws, we), or None.
    Arrays are for one day; indices are positions. Everything used at bar t has index <= t."""
    if p.variant == "simple":
        for f in range(ws + 2, we):
            g = detect.fvg(h, l, f)
            if g and g[0] == 1 and detect.displacement(o, c, h, l, a, f - 1, p.k_disp, p.rho) == 1:
                return f, g[2], l[f - 2], g[1]
        return None
    sweep = next((t for t in range(ws, we) if l[t] < rl), None)
    if sweep is None:
        return None
    s = next((t for t in range(sweep, we) if c[t] > rl), None)
    if s is None:
        return None
    x = float(l[sweep:s + 1].min())
    xbar = sweep + int(np.argmin(l[sweep:s + 1]))
    sh = detect.last_swing(h, l, before=xbar, now=s, k=p.k_swing, kind="high")
    if sh is None:
        return None
    disp = False
    for u in range(s + 1, we):
        if c[u] < x:
            return None
        disp = disp or detect.displacement(o, c, h, l, a, u, p.k_disp, p.rho) == 1
        if c[u] > sh:
            if not disp:
                return None
            for f in range(s + 1, min(u + p.fvg_after_mss, we - 1) + 1):
                g = detect.fvg(h, l, f)
                if g and g[0] == 1 and g[1] > x:
                    k = max(f, u)   # the setup is only known once the MSS bar has closed: no order before it
                    if k > f and (l[f + 1:k + 1].min() < g[1] or h[f + 1:k + 1].max() >= rh):
                        return None   # FVG run through, or target already reached, before the order could exist
                    return k, g[2], x, g[1]
            return None
    return None


def _trade_long(o, h, l, c, a, ws, we, xe, rl, rh, p: SBParams):
    """Simulate one long (in mirrored space for shorts). Returns a dict or None."""
    st = _setup_long(o, h, l, c, a, ws, we, rl, rh, p)
    if st is None:
        return None
    f, entry, stop, zlo = st
    target = rh
    if not (stop < entry < target) or (target - entry) / (entry - stop) < p.rr_min:
        return None
    fill = None
    for v in range(f + 1, we):
        if l[v] < entry:
            fill = v
            break
        if c[v] < stop or h[v] >= target or c[v] < zlo:
            return None
    if fill is None:
        return None
    return {"order_bar": f, "fill_bar": fill, "entry": entry, "stop": stop, "target": target, "zone_lo": zlo,
            **exit_long(h, l, c, fill, xe, entry, stop, target)}


def exit_long(h, l, c, fill, xe, entry, stop, target) -> dict:
    """Stop checked on the fill bar; then stop before target on each bar; time exit at bar xe-1 close."""
    if l[fill] <= stop:
        return {"exit_bar": fill, "exit": stop, "reason": "stop"}
    for v in range(fill + 1, xe):
        if l[v] <= stop:
            return {"exit_bar": v, "exit": stop, "reason": "stop"}
        if h[v] >= target:
            return {"exit_bar": v, "exit": target, "reason": "target"}
    return {"exit_bar": xe - 1, "exit": float(c[xe - 1]), "reason": "time"}


def run(df: pd.DataFrame, p: SBParams) -> pd.DataFrame:
    """One row per trade. Columns: date, dir, times, prices, reason, risk, gross_r, spread_in/out."""
    ny = detect.ny_index(df)
    mins = detect.minutes_of_day(ny)
    a_prev = detect.atr(df, p.atr_n).shift(1).to_numpy()
    O, H, L, C = (df[k].to_numpy() for k in ("open", "high", "low", "close"))
    S = df["spread"].to_numpy()
    days = pd.Series(np.arange(len(df)), index=ny.date)
    ws_m, we_m, rs_m, re_m, xe_m = (detect.hm(x) for x in (*p.window, *p.ref, p.exit))
    rows = []
    for d, pos in days.groupby(level=0):
        i = pos.to_numpy()
        m = mins[i]
        sel = (m >= min(rs_m, ws_m)) & (m < xe_m)
        if not sel.any():
            continue
        i = i[sel]
        m = mins[i]
        ref = (m >= rs_m) & (m < re_m)
        win = np.flatnonzero((m >= ws_m) & (m < we_m))
        if ref.sum() < p.min_ref_bars or len(win) < 10:
            continue
        o, h, l, c, a = O[i], H[i], L[i], C[i], a_prev[i]
        rl, rh = float(l[ref].min()), float(h[ref].max())
        ws, we, xe = int(win[0]), int(win[-1]) + 1, len(i)
        cands = []
        t = _trade_long(o, h, l, c, a, ws, we, xe, rl, rh, p)
        if t:
            cands.append((1, t))
        # Mirror for shorts: negate prices, swap high/low, swap the range sides.
        t = _trade_long(-o, -l, -h, -c, a, ws, we, xe, -rh, -rl, p)
        if t:
            t = {**t, "entry": -t["entry"], "stop": -t["stop"], "target": -t["target"], "exit": -t["exit"],
                 "zone_lo": -t["zone_lo"]}
            cands.append((-1, t))
        if not cands:
            continue
        side, t = min(cands, key=lambda z: z[1]["fill_bar"])  # first fill wins; one trade per window
        risk = abs(t["entry"] - t["stop"])
        rows.append({
            "date": d, "dir": side,
            "fill_time": ny[i[t["fill_bar"]]], "exit_time": ny[i[t["exit_bar"]]],
            "entry": t["entry"], "stop": t["stop"], "target": t["target"], "exit": t["exit"],
            "reason": t["reason"], "risk": risk,
            "gross_r": side * (t["exit"] - t["entry"]) / risk,
            "spread_in": S[i[t["fill_bar"]]], "spread_out": S[i[t["exit_bar"]]],
            "fill_pos": int(i[t["fill_bar"]]), "exit_pos": int(i[xe - 1]) + 1,
            # FVG: bar that completed it and its far edge (entry is the near edge); used by the CEM journal.
            "order_pos": int(i[t["order_bar"]]), "zone_far": t["zone_lo"],
        })
    return pd.DataFrame(rows)


def net_r(tr: pd.DataFrame, slip_mult: float, commission_bps: float, med_spread: float) -> pd.Series:
    """Net R after one round-trip spread (mean of entry and exit spread), extra slippage on stop
    exits (slip_mult x exit spread) and commission (bps of price per side)."""
    si = tr["spread_in"].fillna(med_spread)
    so = tr["spread_out"].fillna(med_spread)
    cost = (si + so) / 2 + np.where(tr["reason"] == "stop", slip_mult * so, 0.0) \
        + 2 * commission_bps * 1e-4 * tr["entry"].abs()
    return tr["gross_r"] - cost / tr["risk"]


def coin_flip(df: pd.DataFrame, tr: pd.DataFrame, seeds: range) -> np.ndarray:
    """Null baseline: same fill time, entry, stop distance and target distance, random direction.
    Returns the mean gross R per seed."""
    H, L, C = (df[k].to_numpy() for k in ("high", "low", "close"))
    out = []
    for sd in seeds:
        rng = np.random.default_rng(sd)
        rs = []
        for _, r in tr.iterrows():
            side = rng.choice([-1, 1])
            e, sdist, tdist = r["entry"], r["risk"], abs(r["target"] - r["entry"])
            sl = slice(r["fill_pos"], r["exit_pos"])
            h, l, c = H[sl], L[sl], C[sl]
            if side == 1:
                x = exit_long(h, l, c, 0, len(h), e, e - sdist, e + tdist)["exit"]
            else:
                x = -exit_long(-l, -h, -c, 0, len(h), -e, -e - sdist, -e + tdist)["exit"]
            rs.append(side * (x - e) / sdist)
        out.append(float(np.mean(rs)) if rs else float("nan"))
    return np.array(out)
