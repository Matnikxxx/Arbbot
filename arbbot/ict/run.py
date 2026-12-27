"""python -m arbbot.ict.run {download,test} --config configs/ict/default.json

download: fetch and cache Dukascopy 1-minute BID/ASK candles (slow, polite, resumable).
test: run every pre-registered AMD and Silver Bullet trial on the cached data and write
results/ict/<run-id>/ (summary.json, report.md, CSVs). Research only: no order code exists.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import date, datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from arbbot.ict import amd, dukascopy, histdata, silver_bullet as sb


def _d(s: str) -> date:
    return date.fromisoformat(s)


def _years(dc: dict, today: date | None = None) -> list:
    """HistData keys: whole past years, and (year, month) for the current year."""
    s, e, now = _d(dc["start"]), _d(dc["end"]), today or date.today()
    out = []
    for y in range(s.year, e.year + 1):
        if y < now.year:
            out.append(y)
        else:
            out += [(y, m) for m in range(s.month if y == s.year else 1, (e.month if y == e.year else 12) + 1)]
    return out


def r_stats(r: pd.Series, gross: pd.Series, cost_r: pd.Series, years: float) -> dict:
    n = len(r)
    if n == 0:
        return {"n": 0}
    cum = r.cumsum()
    streak = best = 0
    for x in r:
        streak = streak + 1 if x < 0 else 0
        best = max(best, streak)
    se = r.std(ddof=1) / np.sqrt(n) if n > 1 else float("nan")
    pos, neg = r[r > 0].sum(), -r[r < 0].sum()
    return {
        "n": n, "trades_per_year": n / years if years else float("nan"),
        "win_rate": float((r > 0).mean()),
        "mean_r_gross": float(gross.mean()), "mean_r_net": float(r.mean()),
        "ci95_net": [float(r.mean() - 1.96 * se), float(r.mean() + 1.96 * se)] if n > 1 else None,
        "t_net": float(r.mean() / se) if n > 1 and se > 0 else float("nan"),
        "profit_factor_net": float(pos / neg) if neg > 0 else float("inf"),
        "avg_win_r": float(r[r > 0].mean()) if (r > 0).any() else float("nan"),
        "avg_loss_r": float(r[r < 0].mean()) if (r < 0).any() else float("nan"),
        "max_drawdown_r": float((cum - cum.cummax()).min()),
        "longest_losing_streak": best,
        "mean_cost_r": float(cost_r.mean()),
        # Cost multiple at which the gross mean is used up (k = 1 is the modelled cost).
        "break_even_cost_multiple": float(gross.mean() / cost_r.mean()) if cost_r.mean() > 0 else float("nan"),
    }


def run_test(cfg: dict, out_root: Path = Path("results/ict")) -> Path:
    dc = cfg["data"]
    if dc.get("source", "dukascopy") == "histdata":
        df = histdata.load(dc["symbol"], _years(dc), Path(dc["cache"]), dc["assumed_spread"], tuple(dc["price_range"]))
        df = df[(df.index >= pd.Timestamp(dc["start"], tz="UTC")) & (df.index < pd.Timestamp(dc["end"], tz="UTC") + pd.Timedelta(days=1))]
    else:
        df = dukascopy.load(dc["symbol"], _d(dc["start"]), _d(dc["end"]), Path(dc["cache"]),
                            dc["divisor"], tuple(dc["price_range"]))
    med_spread = float(df["spread"].median())
    h = hashlib.sha1(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:6]
    out = out_root / f"{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}-{h}"
    out.mkdir(parents=True)
    periods = {k: (pd.Timestamp(a).date(), pd.Timestamp(b).date()) for k, (a, b) in cfg["periods"].items()}
    summary = {
        "label": cfg["label"], "config": cfg, "trial_count": len(cfg["amd"]) + len(cfg["silver_bullet"]),
        "data": {"bars": len(df), "first": str(df.index[0]), "last": str(df.index[-1]),
                 "median_spread": med_spread, "median_price": float(df["close"].median()),
                 "spread_is_measured": dc.get("source", "dukascopy") == "dukascopy",
                 "session_break_probe_ny": histdata.session_break_probe(df),
                 "open_spike_probe_ny": histdata.open_spike_probe(df)},
        "evidence_label": "Experimental; survivorship not applicable (one index CFD); one broker feed",
        "amd": {}, "silver_bullet": {},
    }
    for t in cfg["amd"]:
        p = amd.AMDParams(asia_min=tuple(t["asia_min"]), manip_min=tuple(t["manip_min"]),
                          dist_min=tuple(t["dist_min"]), close_back_min=t["close_back_min"])
        days = amd.classify_days(df, p)
        days.to_csv(out / f"{t['name']}_days.csv", index=False)
        summary["amd"][t["name"]] = {k: amd.test(days[(days["date"] >= a) & (days["date"] <= b)])
                                     for k, (a, b) in periods.items()}
    sc = cfg["costs"]
    for t in cfg["silver_bullet"]:
        p = sb.SBParams(window=tuple(t["window"]), ref=tuple(t["ref"]), exit=t["exit"], variant=t["variant"])
        tr = sb.run(df, p)
        res = {}
        if len(tr):
            tr["net_r"] = sb.net_r(tr, sc["slippage_spread_mult_on_stops"], sc["commission_bps_per_side"], med_spread)
            tr["cost_r"] = tr["gross_r"] - tr["net_r"]
            tr["hold_min"] = (tr["exit_time"] - tr["fill_time"]).dt.total_seconds() / 60
            tr.drop(columns=["fill_pos", "exit_pos"]).to_csv(out / f"{t['name']}_trades.csv", index=False)
        for k, (a, b) in periods.items():
            sub = tr[(tr["date"] >= a) & (tr["date"] <= b)] if len(tr) else tr
            yrs = (b - a).days / 365.25
            res[k] = r_stats(sub["net_r"], sub["gross_r"], sub["cost_r"], yrs) if len(sub) else {"n": 0}
            if len(sub):
                res[k]["median_hold_min"] = float(sub["hold_min"].median())
                res[k]["exit_reasons"] = sub["reason"].value_counts().to_dict()
                res[k]["by_direction"] = {int(s): float(g["net_r"].mean()) for s, g in sub.groupby("dir")}
                cf = sb.coin_flip(df, sub, range(cfg["coin_flip_seeds"]))
                res[k]["coin_flip_mean_r_gross"] = {"mean": float(np.nanmean(cf)), "std": float(np.nanstd(cf))}
        if len(tr):
            res["by_year_net_r"] = tr.groupby(pd.to_datetime(tr["date"]).dt.year)["net_r"].agg(["count", "mean"]).round(4).to_dict("index")
        summary["silver_bullet"][t["name"]] = res
    (out / "summary.json").write_text(json.dumps(summary, indent=2, default=str))
    (out / "report.md").write_text(report(summary))
    return out


def _f(x, nd=3):
    return "–" if x is None or (isinstance(x, float) and not np.isfinite(x)) else f"{x:.{nd}f}"


def report(s: dict) -> str:
    L = [f"# ICT research run: {s['config']['data']['symbol']}", "",
         "Experimental. One broker CFD feed. Costs: " + ("measured BID/ASK spread per minute"
         if s["data"]["spread_is_measured"] else f"ASSUMED constant spread {s['config']['data'].get('assumed_spread')} points (not measured)")
         + ", plus slippage on stops. Trials in this run: " + str(s["trial_count"]) + ".", "",
         f"Session-break probe (fewest bars, NY time): {s['data']['session_break_probe_ny']}.", "",
         f"Open-spike probe (largest mean 1-min move 08:00-11:00, NY time; 09:30 expected): {s['data']['open_spike_probe_ny']}.", "",
         f"Data: {s['data']['bars']} one-minute bars, {s['data']['first']} to {s['data']['last']}; "
         f"median spread {_f(s['data']['median_spread'])} points.", "", "## AMD hypothesis test", "",
         "| Trial | Period | Days | P(up) | Bull n | Bull hit | Bear n | Bear hit | Combined z | p | Bull net bps | Bear net bps |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for name, per in s["amd"].items():
        for k, r in per.items():
            if not r.get("n_days"):
                continue
            L.append(f"| {name} | {k} | {r['n_days']} | {_f(r['p_up_all_days'])} | {r['bull']['n']} | {_f(r['bull']['hit_rate'])} | "
                     f"{r['bear']['n']} | {_f(r['bear']['hit_rate'])} | {_f(r['combined_z'],2)} | {_f(r['combined_p_two_sided'])} | "
                     f"{_f(r['bull']['mean_signed_bps_net'],1)} | {_f(r['bear']['mean_signed_bps_net'],1)} |")
    L += ["", "## Silver Bullet", "",
          "| Trial | Period | Trades | /yr | Win% | Mean R gross | Mean R net | 95% CI net | t | PF net | Max DD (R) | Break-even cost × | Coin-flip R gross |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for name, per in s["silver_bullet"].items():
        for k in s["config"]["periods"]:
            r = per.get(k, {"n": 0})
            if not r.get("n"):
                L.append(f"| {name} | {k} | 0 | | | | | | | | | | |")
                continue
            ci = r["ci95_net"] or [float("nan")] * 2
            L.append(f"| {name} | {k} | {r['n']} | {_f(r['trades_per_year'],1)} | {_f(100*r['win_rate'],1)} | {_f(r['mean_r_gross'])} | "
                     f"{_f(r['mean_r_net'])} | [{_f(ci[0])}, {_f(ci[1])}] | {_f(r['t_net'],2)} | {_f(r['profit_factor_net'],2)} | "
                     f"{_f(r['max_drawdown_r'],1)} | {_f(r['break_even_cost_multiple'],2)} | {_f(r['coin_flip_mean_r_gross']['mean'])} |")
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(prog="arbbot.ict.run")
    ap.add_argument("cmd", choices=["download", "test", "cem", "daytrade", "winrate", "filters", "grid", "learn", "propsearch", "propswing", "propfrozen", "propetf", "propportfolio", "fxspreads", "propfast", "etfdip", "indexdip", "indexrecent", "multi", "down3check", "dips", "spot", "momentum", "combo", "momentumetf", "account", "ifvg", "hours"])
    ap.add_argument("--config", default="configs/ict/default.json")
    a = ap.parse_args(argv)
    cfg = json.loads(Path(a.config).read_text())
    dc = cfg["data"]
    if a.cmd == "download" and any(m.get("source") == "fxcm" for m in dc.get("symbols", [])):
        from arbbot.ict import fxcm
        ys = list(range(pd.Timestamp(dc["start"]).year, pd.Timestamp(dc["end"]).year + 1))
        for m in dc["symbols"]:
            if m.get("source") == "fxcm":
                fxcm.download(m["symbol"], ys, Path("data/ict/fxcm"), dc.get("pause_seconds", 1.0))
    elif a.cmd == "download" and dc.get("source", "dukascopy") == "histdata":
        for sym in ([m["symbol"] for m in dc["symbols"] if m.get("source", dc["source"]) == "histdata"]
                    if "symbols" in dc else [dc["symbol"]]):
            try:
                histdata.download(sym, _years(dc), Path(dc["cache"]), dc["pause_seconds"])
            except RuntimeError as e:   # report and continue; the test step fails later if data is missing
                print(f"{sym}: download failed: {e}")
    elif a.cmd == "learn":
        from arbbot.ict import winrate
        print(winrate.run_learn(cfg))
    elif a.cmd in ("propfrozen", "propetf", "propportfolio"):
        from arbbot.ict import prop_swing
        print({"propfrozen": prop_swing.run_frozen, "propetf": prop_swing.run_etf, "propportfolio": prop_swing.run_portfolio}[a.cmd](cfg))
    elif a.cmd == "down3check":
        from arbbot.ict import etf_dip, multi
        print(multi.etf_history(cfg), etf_dip.index_recent(cfg))
    elif a.cmd == "spot":
        from arbbot.ict import multi
        print(multi.spot_run(cfg))
    elif a.cmd in ("combo", "momentumetf"):
        from arbbot.ict import momentum
        print({"combo": momentum.combo, "momentumetf": momentum.vendor}[a.cmd](cfg))
    elif a.cmd == "momentum":
        from arbbot.ict import momentum
        print(momentum.run(cfg))
    elif a.cmd == "account":
        from arbbot.ict import multi
        print(multi.account_report(cfg))
    elif a.cmd == "hours":
        from arbbot.ict import hours
        print(hours.run(cfg))
    elif a.cmd == "ifvg":
        from arbbot.ict import ifvg
        print(ifvg.run(cfg))
    elif a.cmd == "dips":
        from arbbot.ict import multi
        print(multi.dips_run(cfg))
    elif a.cmd == "multi":
        from arbbot.ict import multi
        print(multi.run(cfg))
    elif a.cmd == "indexrecent":
        from arbbot.ict import etf_dip
        print(etf_dip.index_recent(cfg))
    elif a.cmd == "indexdip":
        from arbbot.ict import etf_dip
        print(etf_dip.index_run(cfg))
    elif a.cmd == "etfdip":
        from arbbot.ict import etf_dip
        print(etf_dip.run(cfg))
    elif a.cmd == "propfast":
        from arbbot.ict import prop_fast
        print(prop_fast.run(cfg))
    elif a.cmd == "fxspreads":
        from arbbot.ict import prop_fast
        print(prop_fast.spreads(cfg))
    elif a.cmd == "propswing":
        from arbbot.ict import prop_swing
        print(prop_swing.run(cfg))
    elif a.cmd == "propsearch":
        from arbbot.ict import prop_models
        print(prop_models.run(cfg))
    elif a.cmd == "grid":
        from arbbot.ict import winrate
        print(winrate.run_grid(cfg))
    elif a.cmd == "filters":
        from arbbot.ict import winrate
        print(winrate.run_filters(cfg))
    elif a.cmd == "winrate":
        from arbbot.ict import winrate
        print(winrate.run(cfg))
    elif a.cmd == "daytrade":
        from arbbot.ict import daytrade
        print(daytrade.run(cfg))
    elif a.cmd == "cem":
        from arbbot.ict import cem
        print(cem.run(cfg))
    elif a.cmd == "download" and dc.get("source") == "twelvedata":
        pass   # fetched live by the cem command; nothing to cache
    elif a.cmd == "download":
        dukascopy.download(dc["symbol"], _d(dc["start"]), _d(dc["end"]), Path(dc["cache"]), dc["pause_seconds"])
    else:
        print(run_test(cfg))


if __name__ == "__main__":
    main()
