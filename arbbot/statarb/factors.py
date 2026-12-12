"""Factor models, residuals and residual s-scores (STATISTICAL_ARBITRAGE.md Sections 5-15).

[Established]: PCA on the correlation matrix, OLS factor regression, random-matrix noise edge.
[Established] (Avellaneda and Lee 2010, general approach): AR(1)/OU fit to cumulative residuals.
Every function takes one estimation window and uses nothing outside it.
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def mp_edge(n: int, t: int) -> float:
    """Marchenko-Pastur upper edge (1 + sqrt(N/T))^2 for a correlation matrix."""
    return (1 + np.sqrt(n / t)) ** 2


def pca(R: np.ndarray) -> dict:
    """R: T x N returns. Eigen-decomposition of the sample correlation matrix, largest first."""
    T, N = R.shape
    sd = R.std(axis=0, ddof=1)
    Z = (R - R.mean(axis=0)) / np.where(sd > 0, sd, 1)
    C = Z.T @ Z / (T - 1)
    lam, V = np.linalg.eigh(C)
    o = np.argsort(lam)[::-1]
    lam, V = lam[o], V[:, o]
    V = V * np.where(V.sum(axis=0) < 0, -1, 1)  # sign convention: positive-sum loadings
    return {"eigenvalues": lam, "eigenvectors": V, "explained": lam / lam.sum(), "Z": Z, "sd": sd,
            "mp_edge": mp_edge(N, T)}


def n_factors(eig: dict, rule: str, k: int) -> int:
    if rule == "mp":
        return max(1, int((eig["eigenvalues"] > eig["mp_edge"]).sum()))
    return min(k, len(eig["eigenvalues"]) - 1)


def regress(R: np.ndarray, F: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Each column of R on [1, F]. Returns (loadings N x K without intercept, residuals T x N)."""
    X = np.column_stack([np.ones(len(F)), F])
    coef, *_ = np.linalg.lstsq(X, R, rcond=None)
    return coef[1:].T, R - X @ coef


def pca_model(R: np.ndarray, rule: str, k: int) -> dict:
    eig = pca(R)
    kk = n_factors(eig, rule, k)
    F = eig["Z"] @ eig["eigenvectors"][:, :kk]  # factor returns (eigenportfolio returns, standardised units)
    B, E = regress(R, F)
    return {"B": B, "E": E, "F": F, "k": kk, "eig": eig}


def sector_model(R: np.ndarray, sectors: np.ndarray) -> dict:
    """Market (equal-weighted) plus own-sector-minus-market, per stock (Section 13.1).

    Leave-one-out sector averages remove the stock's own return from its sector factor (the bias
    flagged in STATISTICAL_ARBITRAGE.md Section 12).
    """
    T, N = R.shape
    m = R.mean(axis=1)
    E = np.empty_like(R)
    B = np.zeros((N, 1))
    for i in range(N):
        same = (sectors == sectors[i])
        same[i] = False
        g = (R[:, same].mean(axis=1) - m) if same.any() else np.zeros(T)
        b, e = regress(R[:, [i]], np.column_stack([m, g]))
        B[i, 0] = b[0, 0]
        E[:, i] = e[:, 0]
    return {"B": B, "E": E, "F": m[:, None], "k": 1, "eig": None}


def s_scores(E: np.ndarray, L: int) -> dict:
    """OU/AR(1) s-scores on the cumulative residual of the last L days (Section 15.3), vectorised.

    X_{t+1} = a + b X_t + zeta; m = a/(1-b); sigma_eq = sd(zeta)/sqrt(1-b^2); s = (X_T - m)/sigma_eq.
    """
    X = np.cumsum(E[-L:], axis=0)
    x0, x1 = X[:-1], X[1:]
    xm, ym = x0.mean(axis=0), x1.mean(axis=0)
    sxx = ((x0 - xm) ** 2).sum(axis=0)
    b = np.where(sxx > 0, ((x0 - xm) * (x1 - ym)).sum(axis=0) / np.where(sxx > 0, sxx, 1), np.nan)
    a = ym - b * xm
    zeta = x1 - (a + b * x0)
    sz = zeta.std(axis=0, ddof=2)
    with np.errstate(invalid="ignore", divide="ignore"):
        m = a / (1 - b)
        seq = sz / np.sqrt(1 - b ** 2)
        s = (X[-1] - m) / seq
        hl = np.log(2) / -np.log(b)
    return {"s": s, "b": b, "half_life": hl, "sigma_eq": seq, "resid_vol": E[-L:].std(axis=0, ddof=1)}


def market_betas(R: np.ndarray) -> np.ndarray:
    m = R.mean(axis=1)
    v = m.var(ddof=1)
    return ((R - R.mean(axis=0)) * (m - m.mean())[:, None]).sum(axis=0) / (len(m) - 1) / v if v > 0 else np.ones(R.shape[1])


def diagnostics(R: pd.DataFrame, sectors: pd.Series, k: int = 5, seed: int = 0) -> dict:
    """Snapshot research diagnostics for reports: PCA spectrum, residual distribution, clustering.

    Clustering here is [Experimental] candidate-discovery research, not used by the baseline signal.
    """
    from scipy.cluster.hierarchy import fcluster, linkage
    from scipy.spatial.distance import squareform
    from scipy.stats import kurtosis, skew
    from sklearn.cluster import KMeans
    from sklearn.metrics import adjusted_rand_score

    X = R.values
    eig = pca(X)
    kk = min(k, X.shape[1] - 1)
    F = eig["Z"] @ eig["eigenvectors"][:, :kk]
    B, E = regress(X, F)
    z = E / E.std(axis=0, ddof=1)
    labels = pd.Categorical(sectors.reindex(R.columns).fillna("Unknown")).codes
    nclus = max(2, len(set(labels)))
    corr = np.corrcoef(X.T)
    D = np.sqrt(np.clip(2 * (1 - corr), 0, None))
    np.fill_diagonal(D, 0)
    hier = fcluster(linkage(squareform(D, checks=False), "average"), nclus, criterion="maxclust")
    loadings = eig["eigenvectors"][:, 1:kk] if kk > 1 else eig["eigenvectors"][:, :1]
    km = KMeans(nclus, n_init=10, random_state=seed).fit_predict(loadings)
    hist, edges = np.histogram(np.clip(z.ravel(), -6, 6), bins=60, range=(-6, 6))
    return {
        "n_stocks": int(X.shape[1]), "n_days": int(X.shape[0]), "start": str(R.index[0].date()), "end": str(R.index[-1].date()),
        "eigenvalues": eig["eigenvalues"][:30].tolist(), "explained": eig["explained"][:30].tolist(),
        "mp_edge": float(eig["mp_edge"]), "n_above_edge": int((eig["eigenvalues"] > eig["mp_edge"]).sum()),
        "pc1_loadings": dict(zip(R.columns, eig["eigenvectors"][:, 0].round(4).tolist())),
        "mean_corr": float(corr[np.triu_indices_from(corr, 1)].mean()),
        "residual": {"excess_kurtosis": float(kurtosis(z.ravel())), "skew": float(skew(z.ravel())),
                     "share_abs_gt3": float((np.abs(z) > 3).mean()), "normal_share_abs_gt3": 0.0027,
                     "lag1_autocorr": float(np.nanmean([np.corrcoef(E[1:, i], E[:-1, i])[0, 1] for i in range(E.shape[1])])),
                     "hist_counts": hist.tolist(), "hist_edges": edges.tolist()},
        "clustering_experimental": {"n_clusters": nclus,
                                    "hierarchical_ari_vs_sector": float(adjusted_rand_score(labels, hier)),
                                    "kmeans_loadings_ari_vs_sector": float(adjusted_rand_score(labels, km))},
    }
