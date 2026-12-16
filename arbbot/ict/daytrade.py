"""Day-trading search: the CEM entry sequence in every 60- or 30-minute slot of the day. [Experimental]

Pre-registered 2026-12-15 before any result (see configs/ict/daytrade.json):
- Each slot is a window; the slot before it is its reference range (the liquidity swept and the
  target). Strict Silver Bullet sequence, one trade per slot, every position flat by 16:00 NY.
- Grid: slot 60 or 30 min x hours killzones (02-05, 08-12, 13-16 NY) or all (01-16 NY) x minimum
  RR 1.5 or 2.0 = 8 candidates. Each also runs the CEM learn-from-losses rule on development data.
- Selection on development data only: per market >= 150 trades/yr, mean net R > 0, break-even cost
  multiple >= 2, t >= 3 on every market; pick the highest minimum-over-markets t. Then freeze it in
  the config and read the holdout once. Holdout success: mean net R > 0 on every market and pooled t >= 2.
Positions can overlap (a slot's trade may still be open when the next slot fills); the report gives
the maximum number open at once.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from arbbot.ict import cem, histdata


def windows(slot: int, hours: str, rr: float) -> list[dict]:
    spans = [(120, 300), (480, 720), (780, 960)] if hours == "killzones" else [(60, 960)]
    out = []
    for a, b in spans:
        for s in range(a, b, slot):
            f = lambda m: f"{m // 60:02d}:{m % 60:02d}"
            out.append({"name": f(s), "window": [f(s), f(s + slot)], "ref": [f(s - slot), f(s)], "exit": "16:00",
                        "rr_min": rr, "min_ref_bars": int(0.75 * slot),
                        "session": "london" if s < 480 else "am" if s < 720 else "pm"})
    return out


def max_open(j: pd.DataFrame) -> int:
    ev = sorted([(t, 1) for t in pd.to_datetime(j["fill_time"].astype(str), utc=True)] +
                [(t, -1) for t in pd.to_datetime(j["exit_time"].astype(str), utc=True)], key=lambda x: (x[0], x[1]))
    n = best = 0
    for _, d in ev:
        n += d
        best = max(best, n)
    return best


def evaluate(j: pd.DataFrame, years: float) -> dict:
    s = cem.stats(j["net_r"], years)
    if s["n"]:
        cost = (j["gross_r"] - j["net_r"]).mean()
        s["break_even_cost_x"] = round(float(j["gross_r"].mean() / cost), 2) if cost > 0 else None
        s["max_open"] = max_open(j)
    return s


def run(cfg: dict, out_root: Path = Path("results/ict")) -> Path:
    from arbbot.ict.run import _years
    dc, sel = cfg["data"], cfg["selection"]
    h = hashlib.sha1(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:6]
    out = out_root / f"{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}-daytrade-{h}"
    out.mkdir(parents=True)
    per = {k: (pd.Timestamp(a).date(), pd.Timestamp(b).date()) for k, (a, b) in cfg["periods"].items()}
    yrs = {k: (b - a).days / 365.25 for k, (a, b) in per.items()}
    data = {}
    for m in dc["symbols"]:
        df = (cem._twelvedata(m, dc) if m.get("source", dc["source"]) == "twelvedata" else
              histdata.load(m["symbol"], _years(dc), Path(dc["cache"]), m["assumed_spread"], tuple(m["price_range"])))
        data[m["symbol"]] = df[(df.index >= pd.Timestamp(dc["start"], tz="UTC")) & (df.index < pd.Timestamp(dc["end"], tz="UTC") + pd.Timedelta(days=1))]
    part = lambda j, k: j[(j["date"] >= per[k][0]) & (j["date"] <= per[k][1])]
    frozen = cfg.get("frozen")
    cands = [c for c in cfg["candidates"] if frozen is None or c["name"] == frozen["candidate"]]
    rows, journals = [], {}
    for c in cands:
        w = windows(c["slot"], c["hours"], c["rr_min"])
        js = {m: cem.journal(df, w, cfg["costs"]).assign(market=m) for m, df in data.items()}
        dev = {m: part(j, "development") for m, j in js.items()}
        rules = frozen["rules"] if frozen else cem.learn(dev)[0]
        res = {"candidate": c["name"], "rules": rules}
        for m in js:
            res[f"{m} development"] = evaluate(cem.apply(dev[m], rules), yrs["development"])
            if frozen:
                res[f"{m} holdout"] = evaluate(cem.apply(part(js[m], "holdout"), rules), yrs["holdout"])
        devs = [res[f"{m} development"] for m in js]
        res["passes"] = all(d["n"] and d["per_year"] >= sel["min_trades_per_year"] and d["mean_r"] > 0
                            and (d.get("break_even_cost_x") or 0) >= sel["min_break_even_cost_x"]
                            and (d["t"] or 0) >= sel["min_t"] for d in devs)
        res["score_min_t"] = min((d.get("t") or -99) for d in devs)
        rows.append(res)
        journals[c["name"]] = (js, rules)
    passing = [r for r in rows if r["passes"]]
    chosen = max(passing, key=lambda r: r["score_min_t"])["candidate"] if passing else None
    summary = {"label": cfg["label"], "config": cfg, "candidates": rows, "chosen_on_development": chosen, "frozen": frozen}
    if frozen:
        js, rules = journals[frozen["candidate"]]
        hold = pd.concat([cem.apply(part(j, "holdout"), rules) for j in js.values()])
        se = hold["net_r"].std(ddof=1) / np.sqrt(len(hold))
        summary["holdout_pooled"] = {"n": len(hold), "mean_r": round(float(hold["net_r"].mean()), 3),
                                     "t": round(float(hold["net_r"].mean() / se), 2), "total_r": round(float(hold["net_r"].sum()), 1)}
        summary["holdout_success"] = bool(all(r[f"{m} holdout"].get("mean_r", -1) > 0 for r in rows for m in js)
                                          and summary["holdout_pooled"]["t"] >= sel["holdout_min_pooled_t"])
        hold.drop(columns=["fill_pos", "exit_pos", "order_pos"]).sort_values("fill_time").to_csv(out / "journal_holdout.csv", index=False)
    (out / "summary.json").write_text(json.dumps(summary, indent=2, default=str))
    (out / "report.md").write_text(report(summary))
    return out


def report(s: dict) -> str:
    L = ["# Day-trading search (CEM sequence in every slot)", "", "Experimental. HistData CFD bars, ASSUMED spreads, net R.", "",
         "| Candidate | Rules learned | Market, period | Trades | /yr | Win% | Mean R | Total R | t | Max DD R | Break-even cost x | Max open | Passes |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in s["candidates"]:
        for k, v in r.items():
            if isinstance(v, dict) and v.get("n"):
                L.append(f"| {r['candidate']} | {','.join(r['rules']) or '-'} | {k} | {v['n']} | {v['per_year']} | {100*v['win_rate']:.1f} | "
                         f"{v['mean_r']} | {v['total_r']} | {v['t']} | {v['max_dd_r']} | {v.get('break_even_cost_x')} | {v.get('max_open')} | {r['passes']} |")
    L += ["", f"Chosen on development: {s['chosen_on_development']}. Frozen: {s['frozen']}."]
    if s.get("holdout_pooled"):
        L += [f"Holdout pooled: {s['holdout_pooled']}. Holdout success: {s['holdout_success']}."]
    return "\n".join(L) + "\n"
