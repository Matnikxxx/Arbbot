"""Win-rate study for the frozen day-trading strategy (s60_all_rr1.5): exit-management variants from the
SMC guide (MATI Trader, "Boost your win rate with this powerful 50% TP rule"; high-impact news days). [Experimental]

Pre-registered 2026-12-19 before any result (configs/ict/winrate.json). Entries are unchanged; only the exit
management differs:
- base:       full position to the target (the frozen strategy).
- tp1r_be:    close 50% at +1R, move the stop to entry + one spread ("just past breakeven"), rest to target.
- tp_half_be: close 50% halfway to the target, stop to entry + one spread, rest to target.
- fixed_1r:   close everything at +1R.
- tp1r_be_nonfp: tp1r_be, and no trades on the first Friday of the month (NFP approximation).
Selection on 2018-2022 only: highest pooled win rate among variants with mean net R > 0 and t >= 3 on every
market. The 2023-2026 period is then reported once. A win is a trade with net R > 0.

Path rule (conservative): the stop is checked first in every bar, the fill bar checks only the stop, and if
the first target and the new breakeven stop are both inside one bar, the remainder exits at breakeven.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from arbbot.ict import cem, daytrade, histdata


def manage(h, l, c, entry, stop, target, risk, spread, tp1, part, slip_mult):
    """Net R of one long (mirror shorts first). tp1: first target price or None; part: fraction closed there."""
    banked, frac, cur, slipped = 0.0, 1.0, stop, 0.0
    for k in range(len(h)):
        if l[k] <= cur:
            slipped += frac
            out = banked + frac * (cur - entry) / risk
            break
        if k == 0:
            continue
        if tp1 is not None and frac == 1.0 and h[k] >= tp1:
            banked += part * (tp1 - entry) / risk
            frac -= part
            if frac <= 1e-9:
                out = banked
                break
            cur = entry + spread
            if l[k] <= cur:                  # same bar: assume the breakeven stop came after TP1
                slipped += frac
                out = banked + frac * (cur - entry) / risk
                break
        if h[k] >= target:
            out = banked + frac * (target - entry) / risk
            break
    else:
        out = banked + frac * (c[-1] - entry) / risk
    return out - spread / risk - slip_mult * spread * slipped / risk


def variant_r(df: pd.DataFrame, j: pd.DataFrame, v: dict, slip_mult: float) -> pd.Series:
    H, L, C = (df[k].to_numpy() for k in ("high", "low", "close"))
    out = []
    for r in j.itertuples():
        sl = slice(int(r.fill_pos), int(r.exit_pos))
        h, l, c = (H[sl], L[sl], C[sl]) if r.dir == 1 else (-L[sl], -H[sl], -C[sl])
        e, s, t = (r.entry, r.stop, r.target) if r.dir == 1 else (-r.entry, -r.stop, -r.target)
        tp1 = None
        if v["tp1"] == "1r":
            tp1 = e + r.risk
        elif v["tp1"] == "half":
            tp1 = e + (t - e) / 2
        spread = (r.spread_in + r.spread_out) / 2
        if tp1 is not None and tp1 >= t:
            tp1 = None
        out.append(manage(h, l, c, e, s, t, r.risk, spread, tp1, v["part"], slip_mult))
    return pd.Series(out, index=j.index)


def first_friday(d) -> bool:
    d = pd.Timestamp(d)
    return d.weekday() == 4 and d.day <= 7


def run(cfg: dict, out_root: Path = Path("results/ict")) -> Path:
    from arbbot.ict.run import _years
    dc = cfg["data"]
    h = hashlib.sha1(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:6]
    out = out_root / f"{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}-winrate-{h}"
    out.mkdir(parents=True)
    per = {k: (pd.Timestamp(a).date(), pd.Timestamp(b).date()) for k, (a, b) in cfg["periods"].items()}
    w = daytrade.windows(60, "all", 1.5)
    rows, yearly = [], []
    res = {}
    for m in dc["symbols"]:
        df = histdata.load(m["symbol"], _years(dc), Path(dc["cache"]), m["assumed_spread"], tuple(m["price_range"]))
        df = df[(df.index >= pd.Timestamp(dc["start"], tz="UTC")) & (df.index < pd.Timestamp(dc["end"], tz="UTC") + pd.Timedelta(days=1))]
        j = cem.journal(df, w, cfg["costs"])
        for v in cfg["variants"]:
            r = variant_r(df, j, v, cfg["costs"]["slippage_spread_mult_on_stops"])
            jj = j.assign(net_r=r)
            if v.get("skip_nfp"):
                jj = jj[~jj["date"].map(first_friday)]
            for k, (a, b) in per.items():
                x = jj[(jj["date"] >= a) & (jj["date"] <= b)]["net_r"]
                s = cem.stats(x, (b - a).days / 365.25)
                res[(v["name"], m["symbol"], k)] = x
                rows.append({"variant": v["name"], "market": m["symbol"], "period": k, **s})
            for y, g in jj.groupby(pd.to_datetime(jj["date"]).dt.year):
                yearly.append({"variant": v["name"], "market": m["symbol"], "year": int(y), "n": len(g),
                               "win_rate": round(float((g["net_r"] > 0).mean()), 3), "mean_r": round(float(g["net_r"].mean()), 3),
                               "total_r": round(float(g["net_r"].sum()), 1)})
    tab = pd.DataFrame(rows)
    mk = [m["symbol"] for m in dc["symbols"]]
    sel = []
    for v in (cfg["variants"] if "development" in per else []):   # replays without a development period skip selection
        d = tab[(tab.variant == v["name"]) & (tab.period == "development")]
        ok = all((d["mean_r"] > 0) & (d["t"].fillna(0) >= cfg["selection"]["min_t"]))
        pooled = pd.concat([res[(v["name"], m, "development")] for m in mk])
        sel.append({"variant": v["name"], "eligible": bool(ok), "dev_pooled_win_rate": round(float((pooled > 0).mean()), 3),
                    "dev_pooled_mean_r": round(float(pooled.mean()), 3)})
    el = [s for s in sel if s["eligible"]]
    chosen = max(el, key=lambda s: s["dev_pooled_win_rate"])["variant"] if el else None
    summary = {"label": cfg["label"], "config": cfg, "selection": sel, "chosen": chosen,
               "table": rows, "yearly": yearly}
    (out / "summary.json").write_text(json.dumps(summary, indent=2, default=str))
    L = ["# Win-rate study (exit management on the frozen day-trading entries)", "",
         "Experimental. HistData CFD bars, ASSUMED spreads, net R. Win = net R > 0.", "",
         "## Selection (2018-2022 only)", "", "| Variant | Eligible | Pooled win rate | Pooled mean R |", "|---|---|---|---|"]
    L += [f"| {s['variant']} | {s['eligible']} | {s['dev_pooled_win_rate']} | {s['dev_pooled_mean_r']} |" for s in sel]
    L += ["", f"Chosen: {chosen}", "", "## By period", "", "| Variant | Market | Period | Trades | Win% | Mean R | Total R | t | Max DD R |", "|---|---|---|---|---|---|---|---|---|"]
    L += [f"| {r['variant']} | {r['market']} | {r['period']} | {r['n']} | {100*r.get('win_rate',0):.1f} | {r.get('mean_r')} | {r.get('total_r')} | {r.get('t')} | {r.get('max_dd_r')} |" for r in rows]
    L += ["", "## By year", "", "| Variant | Market | Year | Trades | Win% | Mean R | Total R |", "|---|---|---|---|---|---|---|"]
    L += [f"| {y['variant']} | {y['market']} | {y['year']} | {y['n']} | {100*y['win_rate']:.1f} | {y['mean_r']} | {y['total_r']} |" for y in yearly]
    (out / "report.md").write_text("\n".join(L) + "\n")
    return out
