"""Statistical tests for pairs (PAIRS_TRADING.md Sections 3-6, 9, 13, 19, 21).

[Established]: ADF, Engle-Granger (MacKinnon critical values via statsmodels), Johansen, OLS.
[Common practice]: half-life regression, rolling hedge ratio, Kalman hedge ratio, BH FDR use here.
"""
from __future__ import annotations

import math
import warnings

import numpy as np
from statsmodels.tsa.stattools import adfuller, coint
from statsmodels.tsa.vector_ar.vecm import coint_johansen


def ols(y: np.ndarray, x: np.ndarray) -> tuple[float, float]:
    """Intercept and slope of y on x."""
    xm, ym = x.mean(), y.mean()
    sxx = ((x - xm) ** 2).sum()
    b = ((x - xm) * (y - ym)).sum() / sxx if sxx > 0 else float("nan")
    return float(ym - b * xm), float(b)


def engle_granger(y: np.ndarray, x: np.ndarray) -> dict:
    """Both regression directions (Section 5.2). Reported p = min(p_yx, p_xy) x 2, capped at 1
    (Bonferroni for testing two directions)."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        t1, p1, _ = coint(y, x, trend="c", autolag="aic")
        t2, p2, _ = coint(x, y, trend="c", autolag="aic")
    return {"eg_t_yx": float(t1), "eg_p_yx": float(p1), "eg_t_xy": float(t2), "eg_p_xy": float(p2),
            "eg_p": float(min(1.0, 2 * min(p1, p2)))}


def johansen(y: np.ndarray, x: np.ndarray, k_ar_diff: int = 1) -> dict:
    """Trace test for r=0 at 95% (Section 6). Cross-check only."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        res = coint_johansen(np.column_stack([y, x]), det_order=0, k_ar_diff=k_ar_diff)
    trace, cv95 = float(res.lr1[0]), float(res.cvt[0, 1])
    return {"johansen_trace": trace, "johansen_cv95": cv95, "johansen_reject": trace > cv95}


def adf_p(s: np.ndarray) -> float:
    """Plain ADF p-value. Note: on a *fitted* spread this is too lenient (Section 5.3); used only for
    monitoring already-selected pairs, never for selection."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return float(adfuller(s, regression="c", autolag="aic")[1])


def half_life(s: np.ndarray) -> float:
    """t1/2 = ln 2 / -ln(1 + lambda) from ds_t = a + lambda s_{t-1} (Section 13). inf if no reversion."""
    ds, lag = np.diff(s), s[:-1]
    lm = lag - lag.mean()
    den = (lm ** 2).sum()
    if den <= 0:
        return math.inf
    lam = (lm * (ds - ds.mean())).sum() / den
    phi = 1 + lam
    return float(math.log(2) / -math.log(phi)) if 0 < phi < 1 else math.inf


def beta_instability(y: np.ndarray, x: np.ndarray) -> float:
    n = len(y) // 2
    _, b1 = ols(y[:n], x[:n])
    _, b2 = ols(y[n:], x[n:])
    _, b = ols(y, x)
    return float(abs(b1 - b2) / abs(b)) if b and np.isfinite(b) else math.inf


def benjamini_hochberg(p: np.ndarray, q: float) -> np.ndarray:
    """Boolean mask of discoveries controlling the false discovery rate at q (Benjamini-Hochberg)."""
    p = np.asarray(p, float)
    m = len(p)
    if m == 0:
        return np.zeros(0, bool)
    order = np.argsort(p)
    thresh = q * np.arange(1, m + 1) / m
    passed = p[order] <= thresh
    k = np.max(np.nonzero(passed)[0]) + 1 if passed.any() else 0
    mask = np.zeros(m, bool)
    mask[order[:k]] = True
    return mask


class KalmanHedge:
    """Random-walk intercept and hedge ratio (Section 21): theta_t = theta_{t-1} + w, y = [1, x] theta + v.

    R is the formation-window OLS residual variance; Q = delta/(1-delta) * R * I, i.e. the state noise
    is set relative to the observation noise (with log prices an absolute Q, as in price-level
    examples, lets the filter absorb the spread itself). P starts at the OLS coefficient covariance.
    Departure from the document's example parametrisation is recorded in PAIRS_TRADING.md 21.4 notes.
    """

    def __init__(self, a0: float, b0: float, r: float, delta: float, x_form: np.ndarray | None = None):
        self.theta = np.array([a0, b0], float)
        self.R = max(r, 1e-10)
        if x_form is not None and len(x_form) > 2:
            X = np.column_stack([np.ones(len(x_form)), x_form])
            self.P = self.R * np.linalg.inv(X.T @ X)
        else:
            self.P = np.eye(2) * 1e-3
        self.Q = np.eye(2) * self.R * delta / (1 - delta)

    def update(self, x: float, y: float) -> tuple[float, float]:
        """Returns (innovation, innovation variance) then updates the state with today's observation."""
        H = np.array([1.0, x])
        P = self.P + self.Q
        e = y - H @ self.theta
        S = H @ P @ H + self.R
        K = P @ H / S
        self.theta = self.theta + K * e
        self.P = (np.eye(2) - np.outer(K, H)) @ P
        return float(e), float(S)
