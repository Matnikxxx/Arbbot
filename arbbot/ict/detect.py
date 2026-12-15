"""Causal building blocks from research/ICT/COMMON_DEFINITIONS.md (labels D, Experimental).

All functions take a 1-minute frame indexed by UTC timestamps (bar open time) with columns
open/high/low/close. A value at row t uses only rows <= t unless the docstring says otherwise.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

NY = "America/New_York"


def ny_index(df: pd.DataFrame) -> pd.DatetimeIndex:
    """Bar open times in New York wall-clock time (DST-aware; COMMON_DEFINITIONS §11)."""
    return df.index.tz_convert(NY)


def minutes_of_day(idx: pd.DatetimeIndex) -> np.ndarray:
    return (idx.hour * 60 + idx.minute).to_numpy()


def hm(s: str) -> int:
    h, m = s.split(":")
    return int(h) * 60 + int(m)


def atr(df: pd.DataFrame, n: int) -> pd.Series:
    """Simple-mean ATR over the n bars ending at t (COMMON_DEFINITIONS §0)."""
    pc = df["close"].shift(1)
    tr = pd.concat([df["high"] - df["low"], (df["high"] - pc).abs(), (df["low"] - pc).abs()], axis=1).max(axis=1)
    return tr.rolling(n, min_periods=n).mean()


def fvg(h: np.ndarray, l: np.ndarray, t: int) -> tuple[int, float, float] | None:
    """FVG completed at bar t (candle 3 = t). Returns (direction, zone_low, zone_high) or None.
    Bullish: low[t] > high[t-2]; bearish: high[t] < low[t-2] (COMMON_DEFINITIONS §6)."""
    if t < 2:
        return None
    if l[t] > h[t - 2]:
        return 1, h[t - 2], l[t]
    if h[t] < l[t - 2]:
        return -1, h[t], l[t - 2]
    return None


def displacement(o, c, h, l, atr_prev, t, k_d: float, rho: float) -> int:
    """+1/-1 if bar t is a displacement candle (body >= k_d * ATR(t-1), body/range >= rho), else 0."""
    body, rng = abs(c[t] - o[t]), h[t] - l[t]
    a = atr_prev[t]
    if rng <= 0 or not np.isfinite(a) or body < k_d * a or body / rng < rho:
        return 0
    return 1 if c[t] > o[t] else -1


def last_swing(h: np.ndarray, l: np.ndarray, before: int, now: int, k: int, kind: str) -> float | None:
    """Most recent k-fractal swing high ('high') or low ('low') at a bar < `before` that is
    confirmed by bar `now` (needs pivot + k <= now). Scans back at most 240 bars."""
    x = h if kind == "high" else l
    for p in range(min(before - 1, now - k), max(k - 1, before - 240), -1):
        w = x[p - k:p + k + 1]
        if len(w) < 2 * k + 1:
            continue
        others = np.delete(w, k)
        if (kind == "high" and x[p] > others.max()) or (kind == "low" and x[p] < others.min()):
            return float(x[p])
    return None
