"""Historical data quality checks and adjustment verification.

All prices used for research are one adjustment basis (the cache records which). Returns are
computed from that one adjusted series only, and no separate dividend or split cash flows are
added on top, so adjustments cannot be applied twice.
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def check_symbol(df: pd.DataFrame, calendar: pd.DatetimeIndex, start, end,
                 abnormal_move: float = 0.25, gap_sessions: int = 5) -> dict:
    """Quality report for one OHLCV frame against a reference session calendar."""
    out: dict = {"rows": 0, "status": "missing"}
    if df is None or df.empty:
        return out
    dup = int(df.index.duplicated().sum())
    df = df[~df.index.duplicated(keep="last")].sort_index()
    w = df.loc[start:end]
    cal = calendar[(calendar >= pd.Timestamp(start)) & (calendar <= pd.Timestamp(end))]
    if not w.empty:
        cal_in = cal[(cal >= w.index.min()) & (cal <= w.index.max())]
    else:
        cal_in = cal[:0]
    missing = cal_in.difference(w.index)
    extra = w.index.difference(cal)
    px = w[["open", "high", "low", "close"]] if {"open", "high", "low"} <= set(w) else w[["close"]]
    nonpos = int((px <= 0).any(axis=1).sum())
    bad_ohlc = 0
    if {"open", "high", "low"} <= set(w):
        bad_ohlc = int(((w.high < w[["open", "close", "low"]].max(axis=1) - 1e-9) |
                        (w.low > w[["open", "close", "high"]].min(axis=1) + 1e-9)).sum())
    r = np.log(w.close).diff()
    abnormal = r[r.abs() > np.log1p(abnormal_move)]
    # Longest run of missing calendar sessions: a proxy for halts/suspensions/data holes.
    longest = 0
    if len(cal_in):
        miss = pd.Series(cal_in.isin(missing).astype(int), index=cal_in)
        longest = int(miss.groupby((miss == 0).cumsum()).sum().max())
    zero_vol = int((w["volume"] <= 0).sum()) if "volume" in w else None
    out = {
        "rows": int(len(w)),
        "first": str(w.index.min().date()) if len(w) else None,
        "last": str(w.index.max().date()) if len(w) else None,
        "duplicates": dup,
        "missing_sessions": int(len(missing)),
        "missing_pct": float(len(missing) / max(len(cal_in), 1)),
        "extra_sessions": int(len(extra)),
        "nonpositive_prices": nonpos,
        "bad_ohlc": bad_ohlc,
        "abnormal_moves": {str(d.date()): round(float(v), 4) for d, v in abnormal.items()},
        "longest_gap_sessions": longest,
        "suspected_suspension": longest >= gap_sessions,
        "zero_volume_days": zero_vol,
    }
    out["status"] = "ok" if (nonpos == 0 and bad_ohlc == 0 and dup == 0) else "flagged"
    return out


def consensus_calendar(closes: pd.DataFrame, min_share: float = 0.5) -> pd.DatetimeIndex:
    """Sessions present for at least `min_share` of symbols: the reference trading calendar.

    shortcut: derived from the data, not an exchange calendar; swap in an exchange calendar
    package if half-days or exchange-specific holidays matter.
    """
    share = closes.notna().mean(axis=1)
    return closes.index[share >= min_share]


def probe_adjustment(splits_df: pd.DataFrame, all_df: pd.DataFrame, tol: float = 1e-4) -> dict:
    """Compare adjust=splits with adjust=all for one dividend payer.

    If the ratio all/splits changes over time, "all" also adjusts for dividends. Each step in the
    ratio marks an ex-dividend date. The result is recorded as data provenance.
    """
    j = pd.concat([splits_df.close.rename("s"), all_df.close.rename("a")], axis=1).dropna()
    ratio = j.a / j.s
    steps = ratio.pct_change().abs()
    events = steps[steps > tol]
    return {
        "overlap_rows": int(len(j)),
        "ratio_first": float(ratio.iloc[0]) if len(j) else None,
        "ratio_last": float(ratio.iloc[-1]) if len(j) else None,
        "ratio_steps": int(len(events)),
        "all_includes_dividends": bool(len(events) > 0 and abs(ratio.iloc[0] - ratio.iloc[-1]) > tol),
        "step_dates": [str(d.date()) for d in events.index[:20]],
    }
