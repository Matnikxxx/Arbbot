"""Offline tests for arbbot.ict on hand-built synthetic bars (no market data)."""
import lzma
import struct
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from arbbot.ict import amd, detect, dukascopy, silver_bullet as sb

NY = "America/New_York"


def bars(day: str, start: str, end: str, o=100.3, h=100.4, l=100.2, c=100.3) -> pd.DataFrame:
    """Flat 1-minute bars between NY times [start, end) on `day`, indexed in UTC."""
    idx = pd.date_range(f"{day} {start}", f"{day} {end}", freq="1min", inclusive="left", tz=NY)
    df = pd.DataFrame({"open": o, "high": h, "low": l, "close": c, "volume": 1.0, "spread": 0.01}, index=idx)
    return df.tz_convert("UTC")


def setbar(df, day, t, o, h, l, c):
    df.loc[pd.Timestamp(f"{day} {t}", tz=NY).tz_convert("UTC"), ["open", "high", "low", "close"]] = [o, h, l, c]


DAY = "2024-03-05"


def strict_long_day() -> pd.DataFrame:
    df = bars(DAY, "09:00", "16:00")
    setbar(df, DAY, "09:10", 100.3, 102.5, 100.2, 100.3)   # reference high (target)
    setbar(df, DAY, "09:20", 100.3, 100.4, 99.5, 100.3)    # reference low
    setbar(df, DAY, "10:01", 100.3, 100.6, 100.2, 100.3)   # swing high (k=2)
    setbar(df, DAY, "10:02", 100.3, 100.3, 100.2, 100.25)
    setbar(df, DAY, "10:03", 100.25, 100.2, 100.0, 100.0)
    setbar(df, DAY, "10:04", 100.0, 100.0, 99.3, 99.4)     # sweep below 99.5
    setbar(df, DAY, "10:05", 99.4, 99.85, 99.38, 99.8)     # close back inside; FVG candle 1
    setbar(df, DAY, "10:06", 99.8, 100.85, 99.78, 100.8)   # displacement + MSS (close > 100.6)
    setbar(df, DAY, "10:07", 100.8, 100.95, 100.2, 100.9)  # FVG candle 3: zone [99.85, 100.2]
    setbar(df, DAY, "10:08", 100.9, 100.95, 100.5, 100.6)
    setbar(df, DAY, "10:09", 100.6, 100.7, 100.1, 100.5)   # trades through 100.2 -> fill
    df.loc[df.index > pd.Timestamp(f"{DAY} 10:09", tz=NY), ["open", "high", "low", "close"]] = [100.6, 100.7, 100.5, 100.6]
    setbar(df, DAY, "10:30", 100.6, 102.6, 100.5, 102.4)   # target
    return df


P = sb.SBParams(window=("10:00", "11:00"), ref=("09:00", "10:00"), exit="16:00", variant="strict")


def test_decode_roundtrip():
    recs = [(0, 100123, 100200, 100000, 100300, 5.0), (60, 100200, 100100, 100050, 100250, 0.0)]
    raw = lzma.compress(b"".join(struct.pack(">5If", *r) for r in recs), format=lzma.FORMAT_ALONE)
    df = dukascopy.decode(raw, date(2024, 1, 3), 1000)
    assert list(df.columns) == ["open", "high", "low", "close", "volume"]
    assert df.iloc[0].tolist() == pytest.approx([100.123, 100.3, 100.0, 100.2, 5.0])
    assert df.index[1] == pd.Timestamp("2024-01-03 00:01", tz="UTC")
    assert dukascopy.decode(b"", date(2024, 1, 3), 1000).empty


def test_fvg_is_a_gap_not_a_higher_low():
    h = np.array([10.0, 11.0, 12.0])
    assert detect.fvg(h, np.array([9.0, 9.5, 10.5]), 2) == (1, 10.0, 10.5)
    assert detect.fvg(h, np.array([9.0, 9.5, 9.8]), 2) is None   # higher low only (R4's bug)


def test_strict_long_trade():
    tr = sb.run(strict_long_day(), P)
    assert len(tr) == 1
    t = tr.iloc[0]
    assert (t["dir"], t["entry"], t["stop"], t["target"], t["reason"]) == (1, 100.2, 99.3, 102.5, "target")
    assert t["fill_time"] == pd.Timestamp(f"{DAY} 10:09", tz=NY)
    assert t["gross_r"] == pytest.approx(2.3 / 0.9)


def test_short_is_mirror_of_long():
    df = strict_long_day()
    m = df.copy()
    m["open"], m["close"] = 200 - df["open"], 200 - df["close"]
    m["high"], m["low"] = 200 - df["low"], 200 - df["high"]
    t = sb.run(m, P).iloc[0]
    assert (t["dir"], t["entry"], t["stop"], t["target"]) == (-1, pytest.approx(99.8), pytest.approx(100.7), pytest.approx(97.5))
    assert t["gross_r"] == pytest.approx(2.3 / 0.9)


def test_no_lookahead_future_bars_do_not_change_the_entry():
    a = sb.run(strict_long_day(), P).iloc[0]
    df = strict_long_day()
    after = df.index > pd.Timestamp(f"{DAY} 10:09", tz=NY)
    df.loc[after, ["open", "high", "low", "close"]] = [90.0, 90.1, 89.9, 90.0]   # crash after the fill
    b = sb.run(df, P).iloc[0]
    assert (a["fill_time"], a["entry"], a["stop"]) == (b["fill_time"], b["entry"], b["stop"])
    assert b["reason"] == "stop" and b["gross_r"] == pytest.approx(-1.0)


def test_same_bar_stop_and_target_counts_as_stop():
    df = strict_long_day()
    setbar(df, DAY, "10:30", 100.6, 102.6, 99.0, 100.0)
    assert sb.run(df, P).iloc[0]["reason"] == "stop"


def test_stop_on_fill_bar():
    df = strict_long_day()
    setbar(df, DAY, "10:09", 100.6, 100.7, 99.2, 100.5)
    t = sb.run(df, P).iloc[0]
    assert t["reason"] == "stop" and t["fill_time"] == t["exit_time"]


def test_net_r_charges_spread_and_stop_slippage():
    tr = pd.DataFrame({"gross_r": [2.0, -1.0], "risk": [1.0, 1.0], "entry": [100.0, 100.0],
                       "reason": ["target", "stop"], "spread_in": [0.1, 0.1], "spread_out": [0.1, np.nan]})
    assert sb.net_r(tr, 1.0, 0.0, 0.2).tolist() == pytest.approx([1.9, -1.0 - 0.15 - 0.2])


def amd_day(low_bar=(99.7, 99.8), back_close=100.0, end_close=101.0):
    asia = bars("2024-03-04", "20:00", "23:59", 100.0, 100.1, 99.9, 100.0)
    asia = pd.concat([asia, bars("2024-03-04", "23:59", "23:59:59", 100.0, 100.1, 99.9, 100.0)])
    day = bars(DAY, "00:00", "16:00", 100.0, 100.05, 99.95, 100.0)
    setbar(day, DAY, "02:30", 100.0, 100.0, low_bar[0], low_bar[1])
    setbar(day, DAY, "02:40", 99.8, back_close, 99.8, back_close)
    setbar(day, DAY, "15:59", 100.5, end_close, 100.5, end_close)
    return pd.concat([asia, day])


def test_amd_bull_day_and_outcome():
    d = amd.classify_days(amd_day(), amd.AMDParams())
    r = d[d["date"] == date(2024, 3, 5)].iloc[0]
    assert r["kind"] == "bull" and r["delta"] == pytest.approx(1.0)


def test_amd_breakout_without_close_back():
    df = amd_day(back_close=99.85)
    hold = (df.index >= pd.Timestamp(f"{DAY} 02:30", tz=NY)) & (df.index < pd.Timestamp(f"{DAY} 03:40", tz=NY))
    df.loc[hold, ["high", "close"]] = [99.88, 99.85]   # stays below the Asia low (99.9) for over 60 min
    d = amd.classify_days(df, amd.AMDParams())
    assert d.iloc[-1]["kind"] == "breakout_down"


def test_ict_package_is_independent_of_other_strategies():
    src = "".join(p.read_text() for p in Path("arbbot/ict").glob("*.py"))
    for other in ("arbbot.pairs", "arbbot.statarb"):
        assert f"from {other}" not in src and f"import {other}" not in src


def _write_cache(df: pd.DataFrame, root: Path, sym: str, divisor: float):
    for side, add in (("BID", 0.0), ("ASK", 0.01)):
        for d, g in df.groupby(df.index.date):
            t0 = pd.Timestamp(d, tz="UTC")
            recs = [struct.pack(">5If", int((ts - t0).total_seconds()),
                                *(int(round((r[k] + add) * divisor)) for k in ("open", "close", "low", "high")), 1.0)
                    for ts, r in g.iterrows()]
            p = root / sym / side / f"{d.isoformat()}.bi5"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(lzma.compress(b"".join(recs), format=lzma.FORMAT_ALONE))


def test_run_test_end_to_end(tmp_path):
    from arbbot.ict import run
    a, b = amd_day(), strict_long_day()
    _write_cache(pd.concat([a[~a.index.isin(b.index)], b]).sort_index(), tmp_path / "cache", "SYN", 1000)
    cfg = {
        "label": "synthetic", "coin_flip_seeds": 3,
        "data": {"symbol": "SYN", "divisor": 1000, "price_range": [50, 150], "start": "2024-03-04",
                 "end": "2024-03-05", "cache": str(tmp_path / "cache"), "pause_seconds": 0},
        "periods": {"train": ["2024-01-01", "2024-12-31"], "validation": ["2025-01-01", "2025-06-30"],
                    "test": ["2025-07-01", "2025-12-31"]},
        "costs": {"slippage_spread_mult_on_stops": 1.0, "commission_bps_per_side": 0.0},
        "amd": [{"name": "a", "asia_min": [-240, 0], "manip_min": [120, 300], "dist_min": [510, 960], "close_back_min": 60}],
        "silver_bullet": [{"name": "s", "window": ["10:00", "11:00"], "ref": ["09:00", "10:00"], "exit": "16:00", "variant": "strict"}],
    }
    out = run.run_test(cfg, tmp_path / "results")
    import json
    s = json.loads((out / "summary.json").read_text())
    assert s["silver_bullet"]["s"]["train"]["n"] == 1
    assert s["silver_bullet"]["s"]["train"]["mean_r_net"] < s["silver_bullet"]["s"]["train"]["mean_r_gross"]
    assert (out / "report.md").read_text().startswith("# ICT research run")


def test_histdata_parse_ny_local_to_utc():
    from arbbot.ict import histdata
    df = histdata.parse(b"20240705 120000;100.1;100.5;99.9;100.2;0\n20240105 120000;1;2;0.5;1.5;0\n")
    # NY local time with DST: noon -> 16:00 UTC in July (EDT), 17:00 UTC in January (EST).
    assert list(df.index) == [pd.Timestamp("2024-07-05 16:00", tz="UTC"), pd.Timestamp("2024-01-05 17:00", tz="UTC")]
    assert df.iloc[0][["open", "high", "low", "close"]].tolist() == [100.1, 100.5, 99.9, 100.2]


def test_run_test_histdata_source(tmp_path):
    import io, json, zipfile
    from arbbot.ict import run
    a, b = amd_day(), strict_long_day()
    df = pd.concat([a[~a.index.isin(b.index)], b]).sort_index()
    est = df.index.tz_convert("America/New_York").tz_localize(None)
    lines = "".join(f"{t:%Y%m%d %H%M%S};{r.open};{r.high};{r.low};{r.close};0\n" for t, r in zip(est, df.itertuples()))
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("DAT_ASCII_SYN_M1_2024.csv", lines)
    (tmp_path / "c" / "SYN").mkdir(parents=True)
    (tmp_path / "c" / "SYN" / "2024.zip").write_bytes(buf.getvalue())
    cfg = json.loads(Path("configs/ict/default.json").read_text())
    cfg["data"].update({"symbol": "SYN", "cache": str(tmp_path / "c"), "price_range": [50, 150],
                        "start": "2024-03-04", "end": "2024-03-05"})
    cfg["periods"]["train"] = ["2024-01-01", "2024-12-31"]
    cfg["coin_flip_seeds"] = 2
    s = json.loads((run.run_test(cfg, tmp_path / "r") / "summary.json").read_text())
    t = s["silver_bullet"]["sb_am_strict"]["train"]
    assert t["n"] == 1 and t["mean_cost_r"] == pytest.approx(1.5 / 0.9)   # one assumed 1.5-point spread
    assert s["data"]["spread_is_measured"] is False


def test_histdata_keys_past_years_and_current_months():
    from datetime import date
    from arbbot.ict import histdata, run
    dc = {"start": "2025-06-01", "end": "2026-11-30"}
    assert run._years(dc, today=date(2026, 12, 15)) == [2025] + [(2026, m) for m in range(1, 12)]
    assert histdata._name((2026, 3)) == "202603" and histdata._name(2025) == "2025"


def test_cem_journal_tags_and_learning_rule():
    from arbbot.ict import cem
    a, b = amd_day(), strict_long_day()
    df = pd.concat([a[~a.index.isin(b.index)], b]).sort_index()
    df["spread"] = 0.0
    w = [{"name": "am", "window": ["10:00", "11:00"], "ref": ["09:00", "10:00"], "exit": "16:00"}]
    j = cem.journal(df, w, {"slippage_spread_mult_on_stops": 1.0, "commission_bps_per_side": 0.0})
    r = j.iloc[0]
    assert len(j) == 1 and r["dir"] == 1 and r["net_r"] == pytest.approx(2.3 / 0.9)
    assert r["bias"] == 0 and not r["bias_ok"]          # no full prior day -> no bias
    assert r["amd_tag"] == "bull" and r["amd_ok"]       # fixture's London swept the Asia low
    assert r["lesson"] == "win"
    # A rule is kept only if the trades it removes lost on every market.
    lose = j.assign(net_r=-1.0)
    kept, _ = cem.learn({"A": lose, "B": lose})
    assert "bias_aligned" in kept and "amd_aligned" not in kept   # amd removes nothing here
    kept, _ = cem.learn({"A": lose, "B": j})
    assert "bias_aligned" not in kept


def test_cem_daily_loss_rule_only_sees_closed_losses():
    from arbbot.ict import cem
    t = lambda s: pd.Timestamp(f"2024-03-05 {s}", tz=NY)
    tr = pd.DataFrame({"date": [date(2024, 3, 5)] * 3, "net_r": [-1.0, 2.0, 1.0],
                       "fill_time": [t("10:05"), t("11:00"), t("15:00")],
                       "exit_time": [t("14:00"), t("12:00"), t("15:30")]})
    # The 11:00 trade filled while the loser was still open; the 15:00 trade came after it closed.
    assert cem.no_prior_loss(tr).tolist() == [True, True, False]


def test_daytrade_windows_use_previous_slot_as_reference():
    from arbbot.ict import daytrade
    w = daytrade.windows(30, "killzones", 1.5)
    assert w[0]["window"] == ["02:00", "02:30"] and w[0]["ref"] == ["01:30", "02:00"] and w[0]["min_ref_bars"] == 22
    assert {x["session"] for x in w} == {"london", "am", "pm"} and w[-1]["window"] == ["15:30", "16:00"]
    assert len(daytrade.windows(60, "all", 2.0)) == 15


def test_forward_ledger_compounds_and_refuses_rebooking(tmp_path):
    from arbbot.ict import forward
    t = lambda s: pd.Timestamp(f"2026-12-16 {s}", tz=NY)
    tr = pd.DataFrame({"date": [date(2026, 12, 16)] * 2, "market": ["A", "B"], "window": ["11:00", "14:00"],
                       "dir": [1, -1], "fill_time": [t("11:05"), t("14:10")], "exit_time": [t("11:30"), t("14:40")],
                       "entry": [100.0, 50.0], "stop": [99.0, 51.0], "target": [103.0, 47.0], "exit": [103.0, 51.0],
                       "reason": ["target", "stop"], "net_r": [3.0, -1.0]})
    p, dp, cfg = tmp_path / "ledger.csv", tmp_path / "days.csv", {"start_balance": 1000, "risk_pct": 1.0}
    out = forward.ledger(tr, cfg, "2026-12-16", p, dp)
    assert out["balance"].tolist() == [1030.0, 1019.7]   # +3% of 1000, then -1% of 1030
    with pytest.raises(SystemExit):
        forward.ledger(tr, cfg, "2026-12-16", p, dp)
    forward.ledger(tr.iloc[0:0], cfg, "2026-12-17", p, dp)    # no-trade day still recorded
    assert pd.read_csv(dp)["balance"].tolist() == [1019.7, 1019.7]


def test_winrate_manage_partial_then_breakeven():
    import numpy as np
    from arbbot.ict import winrate
    # entry 100, stop 99 (risk 1), target 103, no spread. Bar 1 reaches +1R, bar 2 falls back to entry.
    h, l, c = np.array([100.2, 101.2, 100.5]), np.array([99.5, 100.4, 99.9]), np.array([100, 101, 100])
    r = winrate.manage(h, l, c, 100.0, 99.0, 103.0, 1.0, 0.0, 101.0, 0.5, 1.0)
    assert r == pytest.approx(0.5)            # half banked at +1R, rest stopped at breakeven
    r = winrate.manage(h, l, c, 100.0, 99.0, 103.0, 1.0, 0.0, 101.0, 1.0, 1.0)
    assert r == pytest.approx(1.0)            # fixed 1R
    r = winrate.manage(h, l, c, 100.0, 99.0, 103.0, 1.0, 0.0, None, 0.0, 1.0)
    assert r == pytest.approx(0.0)            # base: time exit at the last close (100)
    assert winrate.first_friday("2026-11-06") and not winrate.first_friday("2026-11-13")


def test_winrate_manage_keep_initial_stop():
    import numpy as np
    from arbbot.ict import winrate
    h, l, c = np.array([100.2, 101.2, 100.5]), np.array([99.5, 100.4, 98.9]), np.array([100, 101, 99])
    # half at +1R, initial stop kept: the rest stops at 99 (-1R) -> 0.5 - 0.5 = 0
    assert winrate.manage(h, l, c, 100.0, 99.0, 103.0, 1.0, 0.0, 101.0, 0.5, 1.0, be=False) == pytest.approx(0.0)


def test_winrate_resample_5m():
    import numpy as np
    from arbbot.ict import winrate
    idx = pd.date_range("2024-01-02 14:00", periods=10, freq="1min", tz="UTC")
    df = pd.DataFrame({"open": np.arange(10.0), "high": np.arange(10.0) + 1, "low": np.arange(10.0) - 1,
                       "close": np.arange(10.0) + 0.5, "spread": 0.1}, index=idx)
    r = winrate.resample(df, 5)
    assert len(r) == 2 and r["open"].iloc[1] == 5 and r["high"].iloc[0] == 5 and r["low"].iloc[1] == 4 and r["close"].iloc[0] == 4.5


def test_fxcm_parse_mid_and_spread():
    import gzip
    from arbbot.ict import fxcm
    raw = gzip.compress(b"DateTime,BidOpen,BidHigh,BidLow,BidClose,AskOpen,AskHigh,AskLow,AskClose\n"
                        b"03/06/2022 22:00:00.000,1.0,1.2,0.9,1.1,1.2,1.4,1.1,1.3\n")
    df = fxcm.parse(raw)
    assert str(df.index[0]) == "2022-03-06 22:00:00+00:00"
    assert df["open"].iloc[0] == pytest.approx(1.1) and df["close"].iloc[0] == pytest.approx(1.2)
    assert df["spread"].iloc[0] == pytest.approx(0.2)


def test_prop_simulate_pass_and_daily_fail():
    from arbbot.ict import prop
    rules = {"name": "t", "daily_loss": 5, "max_loss": 10, "consistency": 0.4, "phases": [{"target": 8}]}
    days = pd.date_range("2026-01-05 15:00", periods=5, freq="D", tz="UTC")   # Monday start
    good = pd.DataFrame({"exit_time": days, "net_r": [2.0] * 5})
    assert prop.simulate(good, rules, 1.0)["pass_pct"] == 100.0
    # one 8R day: 8% target hit but best day is 100% of profit, so consistency blocks the pass until more days
    lumpy = pd.DataFrame({"exit_time": days[:1], "net_r": [8.0]})
    assert prop.simulate(lumpy, rules, 1.0)["attempts"] == 0
    bad = pd.DataFrame({"exit_time": [days[0]] * 6, "net_r": [-1.0] * 6})
    assert prop.simulate(bad, rules, 1.0)["fail_daily_pct"] == 100.0


def test_no_edge_on_a_random_walk():
    """An honest engine makes nothing on driftless noise at zero cost. The order used to go live at the FVG
    bar, before the MSS that confirms the setup had closed, and earned about +0.9R a trade on noise."""
    from arbbot.ict import cem, winrate
    rng = np.random.default_rng(1)
    idx = pd.date_range("2022-01-03", "2022-12-30 23:59", freq="1min", tz="America/New_York")
    idx = idx[idx.weekday < 5]
    path = 15000 + np.cumsum(rng.standard_t(4, size=len(idx) * 12) * 0.6).reshape(len(idx), 12)
    o = np.r_[15000, path[:-1, -1]]
    df = pd.DataFrame({"open": o, "high": np.maximum(o, path.max(1)), "low": np.minimum(o, path.min(1)),
                       "close": path[:, -1], "spread": 0.0}, index=idx.tz_convert("UTC"))
    spec = [[f"h{t}", f"{t:02d}:00", f"{t + 1:02d}:00", f"{t + 1:02d}:00", f"{t + 2:02d}:00", "16:00"] for t in range(1, 14)]
    w = winrate._session_windows(spec, 1.5)
    for x in w:
        x["k_disp"] = 0.75
    r = cem.journal(df, w, {"slippage_spread_mult_on_stops": 1.0, "commission_bps_per_side": 0.0})["net_r"]
    assert len(r) > 100
    assert r.mean() < 3 * r.std() / np.sqrt(len(r))


def test_prop_models_have_no_edge_on_a_random_walk():
    from arbbot.ict import prop_models as pm
    rng = np.random.default_rng(3)
    idx = pd.date_range("2022-01-03", "2023-12-29", freq="1min", tz="America/New_York")
    idx = idx[(idx.weekday < 5) & (idx.hour != 17)]
    p = 15000 + np.cumsum(rng.standard_t(4, size=len(idx) * 12) * 0.8).reshape(-1, 12)
    o = np.r_[15000, p[:-1, -1]]
    df = pd.DataFrame({"open": o, "high": np.maximum(o, p.max(1)), "low": np.minimum(o, p.min(1)), "close": p[:, -1],
                       "spread": 1e-9}, index=idx.tz_convert("UTC"))
    x = pm.context(df)
    base = {"window": ["09:30", "11:00"], "exit": "16:00", "max_age": 60, "trend": False, "tp": 1.0}
    for extra in ({"model": "ifvg"}, {"model": "box"}, {"model": "orb", "or_min": 15}, {"model": "noise", "stop_adr": 0.5, "tp": None},
                  {"model": "orbeod", "or_min": 30, "stop_adr": 0.5, "tp": None}, {"model": "last30", "stop_adr": 0.25, "tp": None}):
        j = pm.trades(df, {**base, **extra}, {"slip_mult": 1.0}, x)
        assert len(j) > 50 and j["gross_r"].mean() < 3 * j["gross_r"].std() / np.sqrt(len(j))
        assert (pd.to_datetime(j["fill_time"], utc=True) > pd.to_datetime(j["signal_time"], utc=True)).all()
        if "stop_adr" in extra:
            continue                                       # these skip incomplete days, so the cut below does not apply
        # cutting the future off after the signal must not change the signal
        r = j.iloc[len(j) // 2]
        cut = df[df.index <= pd.Timestamp(r["fill_time"])]
        again = pm.trades(cut, {**base, **extra}, {"slip_mult": 1.0})
        assert again.iloc[-1]["signal_time"] == r["signal_time"] and again.iloc[-1]["stop"] == r["stop"]


def test_swing_has_no_edge_on_a_random_walk_and_marks_add_up():
    from arbbot.ict import prop_models as pm, prop_swing as ps
    rng = np.random.default_rng(5)
    idx = pd.date_range("2012-01-02", "2021-12-31", freq="1min", tz="America/New_York")
    idx = idx[(idx.weekday < 5) & (idx.hour >= 9) & (idx.hour < 16)]
    p = 15000 + np.cumsum(rng.standard_t(4, size=(len(idx), 4)) * 0.8).reshape(-1, 4)
    o = np.r_[15000, p[:-1, -1]]
    df = pd.DataFrame({"open": o, "high": np.maximum(o, p.max(1)), "low": np.minimum(o, p.min(1)), "close": p[:, -1],
                       "spread": 1e-9}, index=idx.tz_convert("UTC"))
    x = pm.context(df)
    cost = {"slip_mult": 1.0, "finance_long": 0.0, "finance_short": 0.0}
    free = {"bias": False, "max_days": 9999}
    for e, k in (("discount", {}), ("sweep", {}), ("cisd", {}), ("rsi2", {}), ("rsi2_25", {}), ("don20", {**free, "exit": "low10"}),
                 ("don55", {**free, "exit": "low20"}), ("tom", {"bias": False, "exit": "never", "max_days": 4})):
        c = {"entry": e, "side": "both", "stop_atr": 1.5, "max_days": 10, **k}
        j = ps.swing(x, c, cost)
        assert len(j) > 30 and abs(j["gross_r"].mean()) < 3 * j["gross_r"].std() / np.sqrt(len(j))
        m = ps.mark(j, x)
        assert abs(m["pnl"].sum() - j["net_r"].sum()) < 1e-6 and (m["low"] <= np.minimum(m["pnl"], 0) + 1e-9).all()
        r = j[(j["dir"] == 1) & (j["reason"] != "stop")].iloc[-3]   # no future bars: same trade when the data end at its exit
        again = ps.swing(pm.context(df.iloc[:r["e"] + 1]), {**c, "side": "long"}, cost)
        assert again.iloc[-1]["a"] == r["a"] and again.iloc[-1]["net_r"] == r["net_r"]


def test_daily_swing_fills_at_the_next_open():
    from arbbot.ict import prop_swing as ps
    rng = np.random.default_rng(7)
    c = 100 * np.exp(np.cumsum(rng.normal(0.0004, 0.01, 3000)))
    o = np.r_[100, c[:-1]] * np.exp(rng.normal(0, 0.002, 3000))
    df = pd.DataFrame({"open": o, "high": np.maximum(o, c) * 1.002, "low": np.minimum(o, c) * 0.998, "close": c},
                      index=pd.bdate_range("1999-01-04", periods=3000))
    j = ps.swing(ps.daily_context(df, 0.0002), {"entry": "rsi2", "side": "both", "stop_atr": 3.0, "max_days": 10},
                 {"slip_mult": 1.0, "finance_long": 0.06, "finance_short": 0.02})
    assert len(j) > 30 and np.allclose(j["entry"], df["open"].to_numpy()[j["a"]])
    q = j[j["reason"] != "stop"]
    assert np.allclose(q["exit"], df["open"].to_numpy()[q["e"]]) and (q["e"] > q["a"]).all()


def test_challenge_uses_the_open_position_low():
    from arbbot.ict import prop_swing as ps
    d = pd.DataFrame({"pnl": [2.0] * 5, "low": [0, 0, -6.0, 0, 0]}, index=pd.date_range("2024-01-01", periods=5))
    r = {"phases": [{"target": 6}], "daily_loss": 5, "max_loss": 10}
    assert ps.challenge(d, r, 1.0)["daily"] == 100.0
    assert ps.challenge(d.assign(low=0.0), r, 1.0)["pass"] == 100.0
    assert ps.challenge(d.assign(low=0.0), r, 1.0, horizon=3)["pass"] == 100.0 and ps.challenge(d.assign(low=0.0), r, 1.0, horizon=1)["unfinished"] == 100.0
    assert ps.challenge(d.assign(low=0.0), {**r, "consistency": 0.3}, 1.0)["pass"] == 100.0  # 2 of 8 is 25%


def test_fast_models_have_no_edge_on_a_random_walk_and_use_no_future_bars():
    from arbbot.ict import prop_fast as pf, prop_swing as ps
    rng = np.random.default_rng(11)
    idx = pd.date_range("2019-01-01", "2021-12-31", freq="1min", tz="America/New_York")
    idx = idx[(idx.weekday < 5) & (idx.hour != 17)]
    p = 15000 + np.cumsum(rng.standard_t(4, size=(len(idx), 4)) * 0.8).reshape(-1, 4)
    o = np.r_[15000, p[:-1, -1]]
    df = pd.DataFrame({"open": o, "high": np.maximum(o, p.max(1)), "low": np.minimum(o, p.min(1)), "close": p[:, -1],
                       "spread": 1e-9}, index=idx.tz_convert("UTC"))
    x = pf.light(df, (570, 960))
    cost = {"slip_mult": 1.0, "finance_long": 0.0, "finance_short": 0.0}
    for c in ({"model": "night", "z": 2.0, "stop_sd": 2.0, "min_edge": 2}, {"model": "breakout", "tp": 1.0}, {"model": "breakout"},
              {"model": "overnight", "when": "all"},
              {"model": "fastdip", "tf": 65, "entry": "rsi2", "side": "long", "bias": False, "stop_atr": 3.0, "max_days": 10}):
        run = getattr(pf, c["model"])
        j = run(x, c, cost)
        assert len(j) > 100 and abs(j["gross_r"].mean()) < 3 * j["gross_r"].std() / np.sqrt(len(j))
        assert abs(ps.mark(j, x)["pnl"].sum() - j["net_r"].sum()) < 1e-6
        r = j[j["reason"] != "stop"].iloc[-9]
        again = run(pf.light(df.iloc[:r["e"] + 2], (570, 960)), c, cost).iloc[-1]
        assert again["a"] == r["a"] and again["e"] == r["e"] and again["net_r"] == r["net_r"]


def test_fxcm_load_skips_broken_weeks(tmp_path):
    import gzip
    from arbbot.ict import fxcm
    head = "DateTime,BidOpen,BidHigh,BidLow,BidClose,AskOpen,AskHigh,AskLow,AskClose\n"
    (tmp_path / "EURUSD_2024_01.csv.gz").write_bytes(gzip.compress((head + "01/02/2024 00:00:00.000" + ",1.1" * 8 + "\n").encode()))
    (tmp_path / "EURUSD_2024_02.csv.gz").write_bytes(gzip.compress(b""))
    (tmp_path / "EURUSD_2024_03.csv.gz").write_bytes((tmp_path / "EURUSD_2024_01.csv.gz").read_bytes()[:-12])
    (tmp_path / "EURUSD_2024_04.csv.gz").write_bytes(b"\0" * 50)
    assert len(fxcm.load("EURUSD", "2024-01-01", "2024-12-31", tmp_path, (1, 2))) == 1


def _etf_panel(n=2500, drift=0.0004, seed=21):
    """Daily bars cut from intraday random paths: a limit order needs a realistic low, not one tied to the close."""
    rng = np.random.default_rng(seed)
    out = {}
    for s in "ABCDEF":
        p = 50 * np.exp(np.cumsum(rng.normal(drift / 40, 0.012 / 40 ** 0.5, (n, 40)).ravel()).reshape(n, 40))
        out[s] = pd.DataFrame({"open": p[:, 0], "high": p.max(1), "low": p.min(1), "close": p[:, -1]}, index=pd.bdate_range("2005-01-03", periods=n))
    return out


def test_etf_dip_engines_agree_and_the_account_adds_up():
    from arbbot.ict import etf_dip as ed
    data = _etf_panel()
    c = {"rsi": 10, "swing_entry": "rsi2", "stop_atr": 3.0, "max_days": 10, "exit": "high"}
    n = ed.cross_check(data, c, 0.0006)
    eq, tr = ed.account(data, c, 0.0006, 6, "2005-01-01", "2030-01-01")
    assert n > 200 and len(tr) >= n - 6                    # a slot for every market: the account takes every trade
    ref = pd.concat([pd.DataFrame(ed.trades(ed.arrays(d), c, 0.0006)).query("reason != 'open'") for d in data.values()])
    assert np.isclose(tr["ret"].sum(), ref["ret"].sum()) and len(tr) == len(ref)
    if not tr.attrs["open"]:
        assert np.isclose(eq.iloc[-1], 1 + tr["pnl"].sum())
    # no future data: the account's past does not change when later bars are removed
    cut = {s: d.iloc[:1800] for s, d in data.items()}
    e2, _ = ed.account(cut, c, 0.0006, 6, "2005-01-01", "2030-01-01")
    assert np.allclose(eq.iloc[:1800], e2)


def test_etf_dip_has_no_edge_on_random_prices():
    from arbbot.ict import etf_dip as ed
    q = [ed.arrays(d) for s in range(4) for d in _etf_panel(4000, 0.0, s).values()]
    for c in ({"stop_atr": 3.0, "exit": "high"}, {"stop_atr": 1000.0, "exit": "ma5"}, {"stop_atr": 3.0, "exit": "ma5", "limit_atr": 0.5}):
        r = np.array([t["ret"] for x in q for t in ed.trades(x, {"rsi": 10, "max_days": 10, **c}, 0.0)])
        assert len(r) > 700 and abs(r.mean()) < 3 * r.std() / len(r) ** 0.5
    assert ed.account_check(_etf_panel(), {"rsi": 25, "max_days": 10, "stop_atr": 3.0, "exit": "ma5", "limit_atr": 0.5}, 0.0006) > 200


def test_index_dip_account_and_close_timing():
    from arbbot.ict import etf_dip as ed
    d = _etf_panel()["A"]
    m, cfg = {"symbol": "A", "assumed_spread": 0.01}, {"slip": 0.5, "finance_long": 0.06}
    c = {"rsi": 25, "stop_atr": 1000.0, "max_days": 10, "exit": "ma5"}
    late = d.assign(open=d["close"].shift() * 1.0001).iloc[1:]    # a fill just after the signal, stored in the next row
    for w, x in (("open", d), ("close", late)):
        tr = ed._index_trades(m, x, c, w, cfg)
        assert len(tr) > 50 and (tr["ret"] < tr["gross"]).all()
        assert (tr["bought"] == tr["signal"]).all() if w == "close" else (tr["bought"] > tr["signal"]).all()
        one = tr.iloc[[7]]
        assert np.isclose(ed._index_equity(one, {"A": d}, 1.0).iloc[-1] - 1, one["ret"].iloc[0], atol=2e-3)   # compounding only


def test_multi_gap_models_have_no_edge_on_a_random_walk():
    from arbbot.ict import etf_dip as ed, multi as mu, prop_fast as pf
    rng = np.random.default_rng(4)
    idx = pd.date_range("2012-01-01", "2018-12-31", freq="1min", tz="America/New_York")
    idx = idx[(idx.hour != 17) & ((idx.weekday < 4) | ((idx.weekday == 4) & (idx.hour < 17)) | ((idx.weekday == 6) & (idx.hour > 17)))]
    step = rng.normal(0, 1e-4, (len(idx), 4))
    first = np.r_[True, np.diff(idx.asi8) > 40 * pf.MIN * (1 if idx.unit == "ns" else 1e-3)]
    step[first, 0] += rng.normal(0, 3e-3, first.sum())            # real gaps across every close, drawn without any pull back
    p = 100 * np.exp(np.cumsum(step.ravel())).reshape(-1, 4)
    df = pd.DataFrame({"open": p[:, 0], "high": p.max(1), "low": p.min(1), "close": p[:, -1], "spread": 1e-9}, index=idx.tz_convert("UTC"))
    x = pf.light(df, (570, 960))
    ny = df.assign(day=idx.tz_localize(None).normalize(), mm=idx.hour * 60 + idx.minute)
    s = ny[(ny["mm"] >= 570) & (ny["mm"] < 960)].groupby("day")
    panel = {"open": s.agg(open=("open", "first"), high=("high", "max"), low=("low", "min"), close=("close", "last"))}
    m, cfg = {"symbol": "A", "group": "index"}, {"slip": 0.5, "finance_long": 0.0}
    for f, c in ((mu.weekend_gap, {"gap": 0.1, "stop_x": 1.5}), (mu.weekend_gap, {"gap": 0.1, "stop_x": 3.0}), (mu.open_gap, {"gap": 0.1}),
                 (mu.day_dip, {"drop": 0.25, "target": True}), (mu.day_dip, {"drop": 0.25, "target": False})):
        g = f(m, panel, c, cfg, x)["gross"]
        assert len(g) > 100 and abs(g.mean()) < 3 * g.std() / len(g) ** 0.5


def test_histdata_clock_changes_on_european_dates_from_2019():
    from arbbot.ict import histdata
    row = b"%s 151400;1;2;0.5;1.5;0\n"
    ny = lambda d: histdata.parse(row % d).index[0].tz_convert("America/New_York").strftime("%H:%M")
    assert [ny(d) for d in (b"20260312", b"20261029", b"20260605", b"20260115", b"20180315")] == ["16:14", "16:14", "15:14", "15:14", "15:14"]


def test_dip_signs_use_no_later_bars_and_have_no_edge_on_random_prices():
    from arbbot.ict import etf_dip as ed, multi as mu
    c = {"signs": ["down3", "weak", "rsi10", "monday"], "need": 1, "trend": True, "exit": "ma5", "max_days": 10, "rsi": 1, "stop_atr": 1000.0}
    g = []
    for d in _etf_panel().values():
        x = d.assign(open=d["close"].shift()).iloc[1:]
        q = mu.dip_arrays(x, c)
        assert (mu.dip_arrays(x.iloc[:-50], c)["up"] == q["up"][:-50]).all()
        g.append(ed._index_trades({"symbol": "A", "assumed_spread": 0.0}, x, c, "close", {"slip": 0, "finance_long": 0.0}, q)["gross"])
    g = pd.concat(g)
    assert len(g) > 300 and abs(g.mean()) < 3.5 * g.std() / len(g) ** 0.5


def test_momentum_rules_have_no_edge_on_a_random_walk_and_use_no_later_bars():
    from arbbot.ict import momentum as mo
    rng = np.random.default_rng(8)
    days = pd.bdate_range("2012-01-02", periods=1200, tz="America/New_York")
    idx = pd.DatetimeIndex(np.concatenate([(d + pd.to_timedelta(np.arange(570, 960), "min")).values for d in days.tz_localize(None)])).tz_localize("America/New_York")
    p = 100 * np.exp(np.cumsum(rng.normal(0, 2.5e-4, (len(idx), 4)).ravel())).reshape(-1, 4)
    df = pd.DataFrame({"open": p[:, 0], "high": p.max(1), "low": p.min(1), "close": p[:, -1]}, index=idx.tz_convert("UTC"))
    m = {"symbol": "A", "cost_abs": 0.0, "cost_frac": 0.0, "finance": 0.0}
    P, Q = mo.panel(df, 570, 960), mo.panel(df.iloc[:-390 * 100], 570, 960)
    for f, c in ((mo.noise, {"band": 1.0, "short": True}), (mo.orb, {"n": 15, "short": True}), (mo.last30, {}), (mo.overnight, {"when": "half", "up": False, "exit": "open"}), (mo.first_break, {"side": "both"}), (mo.first_break, {"side": "trend", "target": 0.3, "stop": 0.6}), (mo.trend, {"n": 20, "out": 10, "short": True})):
        a, b = f(m, P, c), f(m, Q, c)
        assert a.iloc[:len(b) - 1].equals(b.iloc[:-1]) and len(b) > 20
        assert abs(a["gross"].mean()) < 3 * a["gross"].std() / len(a) ** 0.5


def test_inversion_gaps_have_no_edge_on_a_random_walk_and_use_no_later_bars():
    """Fine steps inside the minute: with coarse steps a fill at the exact stop price flatters every rule."""
    from arbbot.ict import ifvg
    rng = np.random.default_rng(6)
    idx = pd.date_range("2021-01-04", "2021-12-31", freq="1min", tz="America/New_York")
    idx = idx[(idx.weekday < 5) & (idx.hour != 17)]
    rows, q = [], 20000.0
    for a in range(0, len(idx), 20000):
        z = q + np.cumsum(rng.standard_normal((min(20000, len(idx) - a), 500)) * 0.23, axis=None).reshape(-1, 500)
        q = z[-1, -1]; rows.append(np.c_[z.max(1), z.min(1), z[:, -1]])
    p = np.vstack(rows); o = np.r_[20000.0, p[:-1, 2]]
    df = pd.DataFrame({"open": o, "high": np.maximum(o, p[:, 0]), "low": np.minimum(o, p[:, 1]), "close": p[:, 2]}, index=idx.tz_convert("UTC"))
    exits = [("swing", 1.0, 0.0), ("swing", 1.5, 0.0), ("swing", 1.0, 0.3), ("swing", 20.0, 1.0)]
    s = ifvg.table(df, 1e-9, tfs=(5,), workers=2, exits=exits)
    for e in exits:
        r = s["%s_%s_%s" % e].dropna()
        assert len(r) > 1000 and abs(r.mean()) < 3.5 * r.std() / len(r) ** 0.5
    # cutting the future off just after a signal must not change that signal
    k = s[s["side"] > 0].iloc[-40]
    x = ifvg.arrays(df.iloc[:int(k["t"]) + 2])
    again = ifvg.setups(x, ifvg.context(x), 5, 1).iloc[-1]
    for c in again.index:
        assert again[c] == k[c] or (pd.isna(again[c]) and pd.isna(k[c])), c


def test_time_of_day_and_trend_rules_use_no_later_bars():
    from arbbot.ict import hours
    rng = np.random.default_rng(9)
    idx = pd.date_range("2021-01-03 18:00", "2022-06-30", freq="1min", tz="America/New_York")
    ny = idx.tz_localize(None)
    idx = idx[(idx.hour != 17) & ((ny + pd.Timedelta(hours=6)).weekday < 5)]
    p = 10000 + np.cumsum(rng.standard_normal(len(idx)))
    df = pd.DataFrame({"open": p, "high": p + 1, "low": p - 1, "close": p}, index=idx.tz_convert("UTC"))
    day = pd.Timestamp("2022-03-15")
    cut = df[df.index < pd.Timestamp("2022-03-15 09:35", tz="America/New_York")]    # inside the day that is traded
    for when in ("all", "above50", "below50", "week_down"):
        (a, x), (b, y) = hours.half_hours(df), hours.half_hours(cut)
        assert hours.sign(x, when)[day] == hours.sign(y, when)[day]
        assert a.loc[day, 9.5] == b.loc[day, 9.5] == df["open"][pd.Timestamp("2022-03-15 09:30", tz="America/New_York")]
    x, y = (hours.week_trend(*hours.half_hours(d), 0.0, 0.0, False) for d in (df, cut))
    n = len(y)
    assert n > 5 and np.allclose(x["r"][:n], y["r"])


def test_candle_facts_use_no_later_bars_and_have_no_edge_on_a_random_walk():
    """Rebuild every fact with the future cut off, and check that no trigger profits on random prices."""
    from arbbot.ict import candles, ifvg
    rng = np.random.default_rng(8)
    idx = pd.date_range("2021-01-04", "2021-10-29", freq="1min", tz="America/New_York")
    idx = idx[(idx.weekday < 5) & (idx.hour != 17)]
    rows, q = [], 20000.0
    for a in range(0, len(idx), 20000):
        z = q + np.cumsum(rng.standard_normal((min(20000, len(idx) - a), 300)) * 0.3, axis=None).reshape(-1, 300)
        q = z[-1, -1]; rows.append(np.c_[z.max(1), z.min(1), z[:, -1]])
    p = np.vstack(rows); o = np.r_[20000.0, p[:-1, 2]]
    df = pd.DataFrame({"open": o, "high": np.maximum(o, p[:, 0]), "low": np.minimum(o, p[:, 1]), "close": p[:, 2]}, index=idx.tz_convert("UTC"))
    sister = df * 1.0 + rng.standard_normal((len(df), 1)) * 5
    for ev, _, _ in candles.table(df, 0.0, sister):
        for e in candles.EXITS:
            for _, g in ev.groupby("trigger"):                           # trades of one day overlap, so the day is the unit
                d = g.groupby("day")[e].sum()
                assert abs(d.sum()) < 4 * (d ** 2).sum() ** 0.5
    for ev, _, _ in candles.table(df, 0.0, sister, 0.0):                 # swing trades overlap for days: the week is the unit
        for e in candles.SWING:
            for _, g in ev.dropna(subset=[e]).groupby("trigger"):
                d = g.groupby(g["day"] // (7 * 86400 * 10**9))[e].sum()
                assert abs(d.sum()) < 4 * (d ** 2).sum() ** 0.5
    x = ifvg.arrays(df)
    F, T, adr = candles.facts(x, sister["low"].to_numpy()); F |= candles.calendar(x)
    for cut in (150001, 180034, 211237, 240608):
        y = ifvg.arrays(df.iloc[:cut])
        F2, T2, adr2 = candles.facts(y, sister["low"].to_numpy()[:cut]); F2 |= candles.calendar(y)
        w = slice(cut - 400, cut)
        for k in F2:
            assert (np.asarray(F2[k])[w] == np.asarray(F[k])[w]).all(), k
        for k in T2:
            assert (np.asarray(T2[k])[w] == np.asarray(T[k])[w]).all(), k
        assert np.allclose(adr2[w], adr[w])


def _walk(seed, days=900):
    """Random five-minute bars, New York time, about 23 hours a day."""
    idx = pd.date_range("2021-01-04", periods=days * 288, freq="5min")
    idx = idx[(idx.weekday < 5) & (idx.hour != 17)]
    z = np.cumsum(np.random.default_rng(seed).standard_normal((len(idx), 20)) * 0.0002, axis=None).reshape(-1, 20)
    o = np.r_[0.0, z[:-1, -1]]
    return pd.DataFrame(np.exp(np.c_[o, np.maximum(o, z.max(1)), np.minimum(o, z.min(1)), z[:, -1]]), index=idx, columns=["open", "high", "low", "close"])


def test_forward_set_uses_no_later_bars_and_has_no_edge_on_random_prices(monkeypatch):
    from arbbot.ict import forward_set as F
    jobs = [(37, "US100"), (39, "AUDCAD"), (40, "US100"), (50, "US100"), (371, "US100")]
    q = _walk(1)
    checked = 0
    for card, m in jobs:
        full = F.trades(card, m, q, F.sessions(q, m in F.FOREX, 5))
        c = pd.DatetimeIndex(full.loc[full["status"] == "closed", "exit_time"])
        assert (len(c) or card in (40, 371)) and (c.strftime("%H:%M") == ("16:40" if card == 39 else "16:05")).all()
        for cut in ("2022-06-15 11:00", "2022-11-02 21:30", "2023-03-08 15:55"):
            p = q[:cut]
            d = F.sessions(p, m in F.FOREX, 5)
            d = d[d.index + pd.Timedelta("16h40min") <= pd.Timestamp(cut)]
            t = F.trades(card, m, p, d)
            t = t[~t["status"].isin(["open", "order waiting"])].reset_index(drop=True)
            want = full[full["exit_time"].isin(t["exit_time"]) & (full["exit_time"] <= p.index[-1])].reset_index(drop=True)
            pd.testing.assert_frame_equal(t, want, check_dtype=False)
            assert len(t) == (full["exit_time"] <= p.index[-1]).sum()
            checked += len(t)
    assert checked > 50
    monkeypatch.setattr(F, "COST", 0.0)
    monkeypatch.setattr(F, "RULES", {k: r | {"fin": 0.0} for k, r in F.RULES.items()})
    for card, m in jobs:
        r = [F.trades(card, m, w, F.sessions(w, m in F.FOREX, 5))["net_r"].dropna().astype(float).sum() for w in (_walk(s) for s in range(10, 22))]
        assert abs(np.mean(r)) < 3.5 * np.std(r, ddof=1) / len(r) ** 0.5, (card, r)


def test_forward_set_scale_and_book():
    from arbbot.ict import forward_set as F
    cash = _walk(3, 6) * 100
    fut = cash * 1.01
    roll = cash.index[700]
    fut[fut.index >= roll] *= 1.012 / 1.0
    m = cash.index.hour * 60 + cash.index.minute
    x = F.scale(fut, cash[(m >= 570) & (m < 960)])
    assert np.allclose(x["close"], cash["close"], rtol=2e-3)
    row = lambda day, st, r, out: dict(card=37, market="US100", side="buy", signal_day=day, status=st, exit_time=out, net_r=r)
    a = pd.DataFrame([row("2026-11-16", "closed", 1.0, "2026-11-18"), row("2026-11-20", "open", 0.1, "2026-11-20")])
    b = pd.DataFrame([row("2026-11-16", "closed", 9.0, "2026-11-18"), row("2026-11-20", "stopped", -1.0, "2026-11-23")])
    t = F.book(b, F.book(a, a.iloc[:0]))
    assert list(t["net_r"]) == [1.0, -1.0] and list(t["balance"]) == [1020.0, 999.6]      # the first booking stands
    t = F.book(pd.concat([b, b.iloc[:1].assign(card=50, net_r=-1.0), b.iloc[:1].assign(card=371, net_r=0.5)]), t)
    assert list(t.loc[t["card"] == 37, "balance"]) == [1020.0, 999.6] and list(t.loc[t["card"] == 50, "balance"]) == [980.0] and list(t.loc[t["card"] == 371, "balance"]) == [1010.0]
