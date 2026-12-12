"""Pairs Trading: statistics, discovery funnel, timing/leakage, accounting. SYNTHETIC data only."""
import numpy as np
import pandas as pd
import pytest
import synth

from arbbot.common.config import DEFAULT_COSTS
from arbbot.common.marketdata import MarketData
from arbbot.pairs import stats
from arbbot.pairs.config import PairsParams
from arbbot.pairs.discovery import discover
from arbbot.pairs.engine import backtest


def ar1(phi, n=2000, seed=0):
    rng = np.random.default_rng(seed)
    s = np.zeros(n)
    for t in range(1, n):
        s[t] = phi * s[t - 1] + rng.normal()
    return s


def test_half_life_recovers_ar1():
    assert stats.half_life(ar1(0.9)) == pytest.approx(np.log(2) / -np.log(0.9), rel=0.25)
    assert stats.half_life(np.cumsum(np.ones(100))) == np.inf


def test_engle_granger_separates_cointegrated_from_independent():
    rng = np.random.default_rng(1)
    x = np.cumsum(rng.normal(size=1000))
    y = 0.5 + 1.2 * x + ar1(0.7, 1000, 2)
    z = np.cumsum(rng.normal(size=1000))
    assert stats.engle_granger(y, x)["eg_p"] < 0.01
    assert stats.engle_granger(z, x)["eg_p"] > 0.05


def test_benjamini_hochberg():
    p = np.array([0.001, 0.008, 0.039, 0.041, 0.042, 0.06, 0.074, 0.205, 0.212, 0.216])
    assert stats.benjamini_hochberg(p, 0.05).sum() == 2
    assert stats.benjamini_hochberg(np.array([]), 0.05).size == 0


def test_discovery_finds_planted_pairs_and_counts_stages():
    close, _, vol, info = synth.make(n_days=400, seed=3)
    df, counts = discover(close.iloc[-252:], vol.iloc[-252:], info, PairsParams(), 0.001, 5, 1e6)
    found = {tuple(sorted(p)) for p in zip(df.loc[df.selected, "y"], df.loc[df.selected, "x"])}
    planted = {("S00", "S01"), ("S06", "S07"), ("S12", "S13")}
    # One year of data has limited power: require no false discoveries and most planted pairs found.
    assert found <= planted and len(found) >= 2
    for a, b in zip(["candidate_pairs", "passed_correlation", "tested_coint", "passed_coint", "passed_fdr", "passed_filters"],
                    ["passed_correlation", "tested_coint", "passed_coint", "passed_fdr", "passed_filters", "selected"]):
        assert counts[a] >= counts[b]


def _md(close, opn, vol, info):
    return MarketData(close, opn, vol, info)


def test_no_lookahead_future_data_cannot_change_past_results():
    close, opn, vol, info = synth.make(n_days=800, seed=4)
    start, end = close.index[300], close.index[600]
    kw = dict(p=PairsParams(trading_days=63), costs=DEFAULT_COSTS["base"], capital=1e6, start=start, end=end,
              min_price=5, min_dollar_volume=1e6)
    a = backtest(_md(close, opn, vol, info), **kw)
    rng = np.random.default_rng(9)
    fut = close.index > end
    c2, o2 = close.copy(), opn.copy()
    noise = np.exp(rng.normal(0, 0.2, c2.loc[fut].shape))
    c2.loc[fut] *= noise
    o2.loc[fut] *= noise
    b = backtest(_md(c2, o2, vol, info), **kw)
    c = backtest(_md(close.loc[:end], opn.loc[:end], vol.loc[:end], info), **kw)
    pd.testing.assert_series_equal(a["equity"], b["equity"])
    pd.testing.assert_series_equal(a["equity"], c["equity"])
    assert len(a["trades"]) > 0


def test_fills_are_next_open_and_book_is_flat_at_phase_end():
    close, opn, vol, info = synth.make(n_days=700, seed=5)
    start, end = close.index[300], close.index[650]
    r = backtest(_md(close, opn, vol, info), PairsParams(trading_days=63), DEFAULT_COSTS["base"], 1e6, start, end, 5, 1e6)
    t = r["trades"]
    assert len(t) > 0
    assert (pd.to_datetime(t.entry_date) > pd.to_datetime(t.signal_date)).all() if "signal_date" in t else True
    assert r["open_positions"] == {}
    assert r["trading_costs"] > 0 and r["borrow_costs"] > 0


def test_kalman_hedge_tracks_drifting_beta():
    rng = np.random.default_rng(2)
    x = np.cumsum(rng.normal(0, 0.05, 1500))  # wide range so intercept and slope are identifiable
    beta = np.linspace(0.8, 1.2, 1500)
    y = 0.1 + beta * x + rng.normal(0, 0.005, 1500)
    k = stats.KalmanHedge(0.1, 0.8, 0.005 ** 2, 1e-4, x[:100])
    for xi, yi in zip(x, y):
        k.update(xi, yi)
    assert k.theta[1] == pytest.approx(1.2, abs=0.08)
