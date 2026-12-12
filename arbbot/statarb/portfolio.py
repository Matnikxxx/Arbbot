"""Neutral portfolio construction (STATISTICAL_ARBITRAGE.md Sections 14, 19-21, 27).

Raw weights proportional to -s (clipped, dead-banded) are projected onto the null space of the
constraint matrix C (Cw = 0): w_perp = (I - C^T (C C^T)^+ C) w_raw, the least-squares-closest
neutral vector. Position caps are applied by clipping and re-projecting (a few alternations), then
the book is scaled to the gross target and, optionally, to an ex-ante volatility target.
"""
from __future__ import annotations

import numpy as np


def project(w: np.ndarray, C: np.ndarray) -> np.ndarray:
    if C is None or len(C) == 0:
        return w
    return w - C.T @ (np.linalg.pinv(C @ C.T) @ (C @ w))


def raw_weights(s: np.ndarray, valid: np.ndarray, dead_band: float, clip_s: float,
                resid_vol: np.ndarray | None = None) -> np.ndarray:
    sig = -np.clip(np.nan_to_num(s), -clip_s, clip_s)
    sig[~valid | (np.abs(np.nan_to_num(s)) < dead_band)] = 0.0
    if resid_vol is not None:
        sig = np.where(resid_vol > 0, sig / np.where(resid_vol > 0, resid_vol, 1), 0.0)
    return sig


def constraints(n: int, kinds: list[str], B: np.ndarray | None, sectors: np.ndarray | None) -> np.ndarray:
    rows = []
    if "dollar" in kinds:
        rows.append(np.ones(n))
    if "factors" in kinds and B is not None:
        rows += list(B.T)
    if "sector" in kinds and sectors is not None:
        for g in np.unique(sectors):
            rows.append((sectors == g).astype(float))
    return np.array(rows) if rows else np.zeros((0, n))


def build(raw: np.ndarray, C: np.ndarray, gross: float, max_weight: float, iters: int = 5) -> np.ndarray:
    w = project(raw, C)
    for _ in range(iters):
        g = np.abs(w).sum()
        if g == 0:
            return w
        w = w * gross / g
        if np.abs(w).max() <= max_weight + 1e-12:
            break
        w = project(np.clip(w, -max_weight, max_weight), C)
    g = np.abs(w).sum()
    return w * gross / g if g > 0 else w


def vol_scale(w: np.ndarray, B: np.ndarray, F: np.ndarray, E: np.ndarray, target: float, max_gross: float) -> float:
    """Leverage multiplier k = target / ex-ante vol, capped so gross stays <= max_gross."""
    Sf = np.atleast_2d(np.cov(F.T))
    D = E.var(axis=0, ddof=1)
    e = B.T @ w
    var = float(e @ Sf @ e + (w ** 2 * D).sum()) * 252
    if var <= 0:
        return 1.0
    k = target / np.sqrt(var)
    g = np.abs(w).sum()
    return float(min(k, max_gross / g if g > 0 else k))
