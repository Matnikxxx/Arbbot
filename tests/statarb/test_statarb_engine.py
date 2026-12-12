"""Statistical Arbitrage: PCA, noise edge, s-scores, neutrality, timing/leakage. SYNTHETIC data only."""
import numpy as np
import pandas as pd
import pytest
import synth

from arbbot.common.config import DEFAULT_COSTS
from arbbot.common.marketdata import MarketData
from arbbot.statarb import factors, portfolio
from arbbot.statarb.config import StatArbParams
from arbbot.statarb.engine import backtest


def test_mp_edge_and_pca_on_pure_noise():
    R = np.random.default_rng(0).normal(size=(500, 50))
    e = factors.pca(R)
    assert factors.mp_edge(50, 500) == pytest.approx((1 + np.sqrt(0.1)) ** 2)
    assert e["eigenvalues"][0] < e["mp_edge"] * 1.1
    assert e["explained"].sum() == pytest.approx(1)
    assert factors.n_factors(e, "mp", 5) == 1  # floor of one factor


def test_pca_finds_planted_factors():
    rng = np.random.default_rng(1)
    F = rng.normal(size=(600, 2))
    B = rng.normal(1, 0.5, size=(40, 2))
    R = F @ B.T * 0.01 + rng.normal(0, 0.005, (600, 40))
    e = factors.pca(R)
    assert (e["eigenvalues"] > e["mp_edge"]).sum() == 2
    m = factors.pca_model(R, "mp", 5)
    assert m["k"] == 2 and abs(np.corrcoef(m["E"][:, 0], R.mean(axis=1))[0, 1]) < 0.3


def test_s_score_sign_and_mean_reversion_coefficient():
    rng = np.random.default_rng(2)
    X = np.zeros((61, 2))
    for t in range(1, 61):
        X[t] = 0.8 * X[t - 1] + rng.normal(0, 1, 2)
    X[-1] = [5.0, -5.0]
    E = np.diff(X, axis=0, prepend=0)
    out = factors.s_scores(E, 60)
    assert out["s"][0] > 1 and out["s"][1] < -1
    assert 0 < out["b"][0] < 1


def test_projection_makes_portfolio_neutral():
    rng = np.random.default_rng(3)
    n = 30
    B = rng.normal(size=(n, 3))
    sectors = np.repeat(["a", "b", "c"], 10)
    C = portfolio.constraints(n, ["dollar", "factors", "sector"], B, sectors)
    w = portfolio.build(rng.normal(size=n), C, gross=1.0, max_weight=0.1)
    assert np.abs(C @ w).max() < 1e-8
    assert np.abs(w).sum() == pytest.approx(1.0)
    raw = portfolio.raw_weights(np.array([2.0, -2.0, 0.1, np.nan]), np.array([True, True, True, True]), 0.5, 3)
    assert raw[0] < 0 < raw[1] and raw[2] == 0 and raw[3] == 0


def test_no_lookahead_future_data_cannot_change_past_results():
    close, opn, vol, info = synth.make(n_days=700, n_sectors=4, per_sector=8, seed=4)
    start, end = close.index[300], close.index[450]
    p = StatArbParams(estimation_window=200, rebalance_days=5)
    kw = dict(p=p, costs=DEFAULT_COSTS["base"], capital=1e6, start=start, end=end, min_price=5, min_dollar_volume=1e6)
    a = backtest(MarketData(close, opn, vol, info), **kw)
    fut = close.index > end
    c2, o2 = close.copy(), opn.copy()
    noise = np.exp(np.random.default_rng(9).normal(0, 0.2, c2.loc[fut].shape))
    c2.loc[fut] *= noise
    o2.loc[fut] *= noise
    b = backtest(MarketData(c2, o2, vol, info), **kw)
    c = backtest(MarketData(close.loc[:end], opn.loc[:end], vol.loc[:end], info), **kw)
    pd.testing.assert_series_equal(a["equity"], b["equity"])
    pd.testing.assert_series_equal(a["equity"], c["equity"])
    assert a["trading_costs"] > 0 and a["open_positions"] == {}
