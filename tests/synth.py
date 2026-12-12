"""SYNTHETIC test data only (never used as research results). Seeded factor model with a few
cointegrated pairs and mean-reverting residuals, in OHLCV form."""
import numpy as np
import pandas as pd


def make(n_days=900, n_sectors=3, per_sector=6, seed=0, start="2015-01-02"):
    rng = np.random.default_rng(seed)
    idx = pd.bdate_range(start, periods=n_days)
    n = n_sectors * per_sector
    mkt = rng.normal(0.0003, 0.01, n_days)
    sec = rng.normal(0, 0.006, (n_days, n_sectors))
    beta = rng.uniform(0.7, 1.3, n)
    ou = np.zeros((n_days, n))
    for t in range(1, n_days):
        ou[t] = 0.9 * ou[t - 1] + rng.normal(0, 0.006, n)
    r = mkt[:, None] * beta + np.repeat(sec, per_sector, axis=1) + rng.normal(0, 0.008, (n_days, n)) + np.diff(ou, axis=0, prepend=0)
    logp = np.log(50) + np.cumsum(r, axis=0)
    # Pair (0,1) in each sector: stock 1 = stock 0 + stationary spread.
    for s in range(n_sectors):
        a, b = s * per_sector, s * per_sector + 1
        sp = np.zeros(n_days)
        for t in range(1, n_days):
            sp[t] = 0.85 * sp[t - 1] + rng.normal(0, 0.01)
        logp[:, b] = logp[:, a] + 0.1 + sp
    syms = [f"S{i:02d}" for i in range(n)]
    close = pd.DataFrame(np.exp(logp), idx, syms)
    opn = close.shift(1).fillna(close) * np.exp(rng.normal(0, 0.002, close.shape))
    vol = pd.DataFrame(rng.uniform(1e6, 2e6, close.shape), idx, syms)
    info = pd.DataFrame({"sector": [f"Sec{i // per_sector}" for i in range(n)],
                         "industry": [f"Ind{i // per_sector}" for i in range(n)],
                         "name": syms}, index=syms)
    return close, opn, vol, info


def dataset(n_days=2000, seed=0, **kw):
    """A dict shaped like arbbot.common.dataset.load() output, built from SYNTHETIC data."""
    from arbbot.common.marketdata import MarketData
    close, opn, vol, info = make(n_days=n_days, seed=seed, **kw)
    cov = pd.DataFrame({"symbol": close.columns, "adjust": "synthetic", "used": True})
    screen = pd.DataFrame({"symbol": close.columns, "eligible": True})
    return {"md": MarketData(close, opn, vol, info), "coverage": cov,
            "screens": {"train": screen, "validation": screen, "test": screen},
            "data_period": {"first": str(close.index[0].date()), "last": str(close.index[-1].date())},
            "adjustment_probe": None, "candidates": info.reset_index()}


def research_config(**kw):
    from arbbot.common.config import ResearchConfig
    return ResearchConfig.model_validate({"periods": {
        "train": {"start": "2016-03-01", "end": "2018-12-31"}, "validation": {"start": "2019-01-01", "end": "2020-06-30"},
        "test": {"start": "2020-07-01", "end": "2021-12-31"}, "forward": {"start": "2022-01-01", "end": "2022-08-31"}},
        "universe": {"filters": {"min_dollar_volume": 1e6}}} | kw)
