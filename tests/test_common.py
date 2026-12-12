"""Shared infrastructure: ledger accounting, costs, metrics, optimiser, registry, classification, data cache."""
import json
import math

import numpy as np
import pandas as pd
import pytest

from arbbot import store
from arbbot import twelvedata as td
from arbbot.common import metrics as M
from arbbot.common import optimize as O
from arbbot.common.classify import classify
from arbbot.common.config import CostScenario, Periods, ResearchConfig
from arbbot.common.ledger import Ledger
from arbbot.common.registry import Run, list_runs
from arbbot.quality import check_symbol, probe_adjustment

ZERO = CostScenario(commission_per_share=0, half_spread_bps=0, slippage_bps=0, impact_bps_at_1pct_adv=0, borrow_bps_annual=0)


def test_ledger_long_short_pnl_and_reconcile():
    L = Ledger(100_000, ZERO)
    L.trade("d1", "A", 100, 50.0)
    L.trade("d1", "B", -200, 20.0)
    px = {"A": 55.0, "B": 18.0}
    assert L.equity(px) == pytest.approx(100_000 + 500 + 400)
    L.trade("d2", "A", -150, 55.0)  # close long and flip short 50
    assert L.realised == pytest.approx(500)
    assert L.pos["A"] == -50 and L.avg_cost["A"] == 55.0
    L.reconcile({"A": 60.0, "B": 25.0})


def test_ledger_costs_and_borrow_reduce_equity_exactly():
    c = CostScenario(commission_per_share=0.01, half_spread_bps=2, slippage_bps=1, impact_bps_at_1pct_adv=5, borrow_bps_annual=252)
    L = Ledger(1e6, c, max_participation=1.0)
    f = L.trade("d", "A", -1000, 100.0, adv_dollars=10e6)  # 1% of ADV
    assert f.cost == pytest.approx(100_000 * (3 + 5) / 1e4 + 10)
    fee = L.accrue_borrow({"A": 100.0})
    assert fee == pytest.approx(100_000 * 252 / 1e4 / 252)
    assert L.equity({"A": 100.0}) == pytest.approx(1e6 - f.cost - fee)
    L.reconcile({"A": 90.0})


def test_ledger_participation_cap_and_not_shortable():
    c = ZERO.model_copy(update={"not_shortable": ["X"]})
    L = Ledger(1e6, c, max_participation=0.05)
    f = L.trade("d", "A", 10_000, 10.0, adv_dollars=1e6)
    assert f.notional == pytest.approx(50_000)
    assert L.trade("d", "X", -10, 10.0) is None and L.rejected[-1][3] == "not shortable"


def test_ledger_reconcile_detects_corruption():
    L = Ledger(1000, ZERO)
    L.trade("d", "A", 1, 10.0)
    L.cash += 5
    with pytest.raises(AssertionError):
        L.reconcile({"A": 10.0})


def test_metrics_basic():
    eq = pd.Series([100, 110, 99, 120], index=pd.bdate_range("2020-01-01", periods=4), dtype=float)
    assert M.drawdown(eq).min() == pytest.approx(99 / 110 - 1)
    r = pd.Series(np.random.default_rng(0).normal(0.001, 0.01, 2000))
    assert M.sharpe(r) == pytest.approx(math.sqrt(252) * r.mean() / r.std())
    assert 0 < M.sharpe_se(r) < 1
    assert M.probabilistic_sharpe(r) > 0.9
    # More trials with dispersed Sharpes raise the bar, so DSR <= PSR.
    assert M.deflated_sharpe(r, list(np.linspace(-0.05, 0.1, 50))) < M.probabilistic_sharpe(r)


def test_performance_report_fields():
    idx = pd.bdate_range("2020-01-01", periods=300)
    eq = pd.Series(1e6 * np.exp(np.cumsum(np.random.default_rng(1).normal(0.0003, 0.005, 300))), idx)
    m = M.performance(eq)
    for k in ("sharpe", "sortino", "max_drawdown", "calmar", "var_95", "es_95", "cagr", "volatility"):
        assert k in m
    pr = M.period_returns(eq)
    assert set(pr) >= {"monthly", "annual"}


def test_optimizer_never_sees_test_and_prefers_stable_region():
    search = {"a": [1, 2, 3], "b": [0, 1]}
    combos = O.candidates(search, "grid", 100, 0)
    assert len(combos) == 6
    # Spike at a=3,b=1 with poor neighbours; plateau around a=1.
    sh = {(1, 0): 1.0, (1, 1): 1.0, (2, 0): 0.9, (2, 1): 0.2, (3, 0): 0.1, (3, 1): 3.0}
    trials = [{"overrides": c, "train": {"sharpe": sh[(c["a"], c["b"])]}, "validation": {"sharpe": sh[(c["a"], c["b"])]},
               "test": {"sharpe": 99.0}} for c in combos]
    best, _ = O.select(trials, search)
    assert combos[best] != {"a": 3, "b": 1}
    # Changing test numbers cannot change selection.
    for t in trials:
        t["test"]["sharpe"] = -99.0
    assert O.select(trials, search)[0] == best
    assert len(O.candidates(search, "random", 4, 0)) == 4


def test_test_access_ledger(tmp_path):
    a = O.record_test_access("pairs", {"x": 1}, "r1", tmp_path)
    b = O.record_test_access("pairs", {"x": 1}, "r2", tmp_path)
    assert a["test_evaluations_total"] == 1 and b["test_evaluations_total"] == 2 and b["this_config_seen_before"]


def test_registry_never_overwrites(tmp_path):
    r = Run("pairs", "1.0.0", root=tmp_path)
    r.write("x.json", {"a": 1})
    r.finish("completed")
    assert list_runs(tmp_path)[0]["status"] == "completed"
    r2 = Run("pairs", "1.0.0", root=tmp_path)
    assert r2.dir != r.dir


def test_periods_must_be_chronological():
    with pytest.raises(Exception):
        Periods.model_validate({"train": {"start": "2016-01-01", "end": "2021-06-30"},
                                "validation": {"start": "2021-01-01", "end": "2022-12-31"}})
    ResearchConfig()  # defaults valid


def _m(sh, days=500, trades=100, dd=-0.05):
    return {"sharpe": sh, "days": days, "trades": trades, "max_drawdown": dd}


@pytest.mark.parametrize("args,expected", [
    ((_m(1), _m(1), _m(1, days=100), _m(1), _m(1), 0.95, 0.5, False), "Insufficient data"),
    ((_m(1), _m(1), _m(-0.2), _m(-0.1), _m(-1), 0.1, 0.5, False), "Rejected"),
    ((_m(1), _m(1), _m(-0.2), _m(0.8), _m(-1), 0.1, 0.5, False), "Not economically viable"),
    ((_m(-1), _m(1), _m(0.6), _m(0.9), _m(0.3), 0.5, 0.5, False), "Unstable"),
    ((_m(1), _m(1), _m(1), _m(1.3), _m(0.6), 0.95, 0.5, False), "Promising"),
    ((_m(1), _m(1), _m(1), _m(1.3), _m(0.6), 0.95, 0.5, True), "Requires further research"),
    ((_m(1), _m(1), _m(0.3), _m(0.6), _m(-0.1), 0.6, 0.5, False), "Requires further research"),
])
def test_classification(args, expected):
    assert classify(*args)["classification"] == expected


def test_quality_checks_flag_problems():
    idx = pd.bdate_range("2020-01-01", periods=30)
    df = pd.DataFrame({"open": 10.0, "high": 11.0, "low": 9.0, "close": 10.0, "volume": 1e6}, idx)
    df.iloc[5, df.columns.get_loc("close")] = -1
    df.iloc[6, df.columns.get_loc("high")] = 5  # high < close
    df.iloc[10, df.columns.get_loc("close")] = 20  # +100% move
    q = check_symbol(df.drop(idx[15:18]), idx, idx[0], idx[-1])
    assert q["nonpositive_prices"] >= 1 and q["bad_ohlc"] >= 1 and q["abnormal_moves"] and q["missing_sessions"] == 3


def test_adjustment_probe():
    idx = pd.bdate_range("2020-01-01", periods=10)
    s = pd.DataFrame({"close": np.full(10, 10.0)}, idx)
    a = pd.DataFrame({"close": [9.8] * 5 + [10.0] * 5}, idx)  # dividend step
    assert probe_adjustment(s, a)["all_includes_dividends"]
    assert not probe_adjustment(s, s)["all_includes_dividends"]


def _bars(dates, close):
    return pd.DataFrame({"open": close, "high": close, "low": close, "close": close, "volume": 1.0}, pd.DatetimeIndex(dates))


def test_cache_incremental_resumable_and_readjustment(tmp_path):
    calls = []
    d1 = pd.bdate_range("2020-01-01", "2020-03-31")
    d2 = pd.bdate_range("2020-01-01", "2020-06-30")

    def fetch(sym, start, end, adjust):
        calls.append((sym, start, end))
        if sym == "BAD":
            raise td.TwelveDataError("time_series BAD: 400 no data")
        dd = d2 if pd.Timestamp(end) > d1[-1] else d1
        dd = dd[dd >= pd.Timestamp(start)]
        scale = 0.9 if (sym == "DIV" and pd.Timestamp(end) > d1[-1]) else 1.0  # history re-adjusted later
        return _bars(dd, np.full(len(dd), 10.0 * scale))

    st = store.update(["A", "DIV", "BAD"], "2020-01-01", "2020-03-31", 100, root=tmp_path, fetch=fetch)
    assert st["fetched"] == ["A", "DIV"] and "BAD" in st["failed"]
    assert store.plan(["A", "DIV", "BAD"], "2020-01-01", "2020-03-31", tmp_path) == []  # resumable, BAD remembered
    calls.clear()
    st = store.update(["A", "DIV"], "2020-01-01", "2020-06-30", 100, root=tmp_path, fetch=fetch)
    assert calls[0][1] > "2020-03-01"  # incremental for A
    assert st.get("readjusted") == ["DIV"]
    div = store.load("DIV", tmp_path)
    assert div.close.nunique() == 1 and div.index[0] == d2[0] and div.index[-1] == d2[-1]
    a = store.load("A", tmp_path)
    assert not a.index.duplicated().any() and len(a) == len(d2)


def test_credit_budget_stops_downloads(tmp_path, monkeypatch):
    def fetch(sym, start, end, adjust):
        td.USAGE["credits"] += 1
        return _bars(pd.bdate_range(start, periods=5), np.ones(5))
    st = store.update(["A", "B", "C"], "2020-01-01", "2020-01-08", 2, root=tmp_path, fetch=fetch)
    assert st["fetched"] == ["A", "B"] and st["skipped_budget"] == ["C"]


def test_twelvedata_backoff_on_rate_limit(monkeypatch):
    monkeypatch.setenv(td.ENV_VAR, "K")
    slept = []
    monkeypatch.setattr(td.time, "sleep", lambda s: slept.append(s))
    import io
    replies = [{"status": "error", "code": 429, "message": "limit"},
               {"status": "ok", "values": [{"datetime": "2024-01-02", "open": "1", "high": "1", "low": "1", "close": "1", "volume": "1"}]}]
    df = td.fetch_prices("AAPL", _open=lambda req, timeout: io.StringIO(json.dumps(replies.pop(0))))
    assert len(df) == 1 and 61 in slept
