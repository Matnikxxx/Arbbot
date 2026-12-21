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


def manage(h, l, c, entry, stop, target, risk, spread, tp1, part, slip_mult, be=True):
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
            if be:
                cur = entry + spread
            if be and l[k] <= cur:                  # same bar: assume the breakeven stop came after TP1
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
        out.append(manage(h, l, c, e, s, t, r.risk, spread, tp1, v["part"], slip_mult, v.get("be", True)))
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
    res, probes, pooled_j = {}, {}, {}
    for m in dc["symbols"]:
        if m.get("source") == "twelvedata":
            df = cem._twelvedata(m, dc)
        else:
            df = histdata.load(m["symbol"], _years(dc), Path(dc["cache"]), m["assumed_spread"], tuple(m["price_range"]))
        df = df[(df.index >= pd.Timestamp(dc["start"], tz="UTC")) & (df.index < pd.Timestamp(dc["end"], tz="UTC") + pd.Timedelta(days=1))]
        if cfg.get("probe"):   # timezone check: FX should show 08:30 (US data) and ~17:00 (rollover) in both seasons
            probes[m["symbol"]] = {"open_spike": histdata.open_spike_probe(df), "session_break": histdata.session_break_probe(df)}
        j = cem.journal(df, w, cfg["costs"])
        for v in cfg["variants"]:
            r = variant_r(df, j, v, cfg["costs"]["slippage_spread_mult_on_stops"])
            jj = j.assign(net_r=r)
            if v.get("skip_nfp"):
                jj = jj[~jj["date"].map(first_friday)]
            pooled_j.setdefault(v["name"], []).append(jj[["date", "net_r", "exit_time"]])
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
    summary = {"label": cfg["label"], "config": cfg, "selection": sel, "chosen": chosen, "probes": probes,
               "table": rows, "yearly": yearly}
    (out / "summary.json").write_text(json.dumps(summary, indent=2, default=str))
    L = ["# Win-rate study (exit management on the frozen day-trading entries)", "",
         "Experimental. HistData CFD bars, ASSUMED spreads, net R. Win = net R > 0.", "",
         "## Selection (2018-2022 only)", "", "| Variant | Eligible | Pooled win rate | Pooled mean R |", "|---|---|---|---|"]
    L += [f"| {s['variant']} | {s['eligible']} | {s['dev_pooled_win_rate']} | {s['dev_pooled_mean_r']} |" for s in sel]
    L += ["", f"Chosen: {chosen}", "", f"Timezone probes: {probes}", "", "## By period", "", "| Variant | Market | Period | Trades | Win% | Mean R | Total R | t | Max DD R |", "|---|---|---|---|---|---|---|---|---|"]
    L += [f"| {r['variant']} | {r['market']} | {r['period']} | {r['n']} | {100*r.get('win_rate',0):.1f} | {r.get('mean_r')} | {r.get('total_r')} | {r.get('t')} | {r.get('max_dd_r')} |" for r in rows]
    L += ["", "## By year", "", "| Variant | Market | Year | Trades | Win% | Mean R | Total R |", "|---|---|---|---|---|---|---|"]
    L += [f"| {y['variant']} | {y['market']} | {y['year']} | {y['n']} | {100*y['win_rate']:.1f} | {y['mean_r']} | {y['total_r']} |" for y in yearly]
    if cfg.get("prop"):   # prop-firm challenge replay, markets pooled, per variant
        from arbbot.ict import prop
        for v in cfg["variants"]:
            L += ["", f"# {v['name']}"] + prop.report(pd.concat(pooled_j[v["name"]]), cfg["prop"])
    (out / "report.md").write_text("\n".join(L) + "\n")
    return out


# ---- ICT mentorship / SMT / AMD filters on the halfway-partial trades (pre-registered 2026-12-19) ----

NY = "America/New_York"


def _hm(t) -> int:
    return t.hour * 60 + t.minute


def flags(j: pd.DataFrame, df: pd.DataFrame, other: pd.DataFrame) -> pd.DataFrame:
    """Boolean rule columns per trade. other = the correlated market (NQ<->ES) for SMT. Uses only data up to the order bar."""
    ft = pd.to_datetime(j["fill_time"].astype(str), utc=True).dt.tz_convert(NY)
    m = ft.map(_hm)
    out = pd.DataFrame(index=j.index)
    out["no_lunch"] = ~((m >= 720) & (m < 810))                                        # Ep 5/41: no 12:00-13:30
    out["killzones"] = ((m >= 120) & (m < 300)) | ((m >= 510) & (m < 660)) | ((m >= 810) & (m < 960))  # Ep 3/8/41
    out["fx_killzones"] = ((m >= 120) & (m < 300)) | ((m >= 420) & (m < 600))          # forex: Ep 8, 02-05 and 07-10 NY
    out["min_risk"] = j["risk"] >= 10 * j["spread_in"]                                  # cost check: stop at least 10 spreads
    out["daily_bias"] = j["bias_ok"].astype(bool)                                      # Ep 7/18/31
    ny = df.index.tz_convert(NY)
    mid_open = pd.Series(df["open"].to_numpy(), index=ny).groupby(ny.date).first()      # first bar at/after 00:00 NY
    o = j["date"].map(mid_open)
    out["midnight_open"] = ((j["dir"] == 1) & (j["entry"] < o)) | ((j["dir"] == -1) & (j["entry"] > o))  # AMD, Ep 16/19
    ony = other.index.tz_convert(NY)
    oth = pd.DataFrame({"h": other["high"].to_numpy(), "l": other["low"].to_numpy()}, index=ony)
    oidx = df.index.tz_convert(NY)
    smt = []
    for r in j.itertuples():
        d = pd.Timestamp(r.date).tz_localize(NY)
        ws = d + pd.Timedelta(hours=int(r.window[:2]))
        i0, i1, i2 = oth.index.searchsorted([ws - pd.Timedelta(hours=1), ws, oidx[int(r.order_pos)]])
        i2 = oth.index.searchsorted(oidx[int(r.order_pos)], side="right")
        ref, win = oth.iloc[i0:i1], oth.iloc[i1:i2]
        if len(ref) < 30 or not len(win):
            smt.append(False)
            continue
        # SMT: this market swept its reference side, the correlated one did not.
        smt.append(bool(win["l"].min() > ref["l"].min()) if r.dir == 1 else bool(win["h"].max() < ref["h"].max()))
    out["smt"] = smt
    return out


def run_filters(cfg: dict, out_root: Path = Path("results/ict")) -> Path:
    from arbbot.ict.run import _years
    dc = cfg["data"]
    h = hashlib.sha1(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:6]
    out = out_root / f"{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}-filters-{h}"
    out.mkdir(parents=True)
    per = {k: (pd.Timestamp(a).date(), pd.Timestamp(b).date()) for k, (a, b) in cfg["periods"].items()}
    w = daytrade.windows(60, "all", 1.5)
    slip = cfg["costs"]["slippage_spread_mult_on_stops"]
    dfs = {}
    for m in dc["symbols"]:
        df = histdata.load(m["symbol"], _years(dc), Path(dc["cache"]), m["assumed_spread"], tuple(m["price_range"]))
        dfs[m["symbol"]] = df[(df.index >= pd.Timestamp(dc["start"], tz="UTC")) & (df.index < pd.Timestamp(dc["end"], tz="UTC") + pd.Timedelta(days=1))]
    a, b = list(dfs)
    J = {}
    for s, o in ((a, b), (b, a)):
        j = cem.journal(dfs[s], w, cfg["costs"]).reset_index(drop=True)
        j["base_r"] = variant_r(dfs[s], j, {"tp1": "half", "part": 0.5}, slip)
        j["keep_stop_r"] = variant_r(dfs[s], j, {"tp1": "half", "part": 0.5, "be": False}, slip)
        J[s] = pd.concat([j, flags(j, dfs[s], dfs[o])], axis=1)
        J[s].drop(columns=["fill_pos", "exit_pos", "order_pos"]).to_csv(out / f"journal_{s}.csv", index=False)

    def st(r):
        return {"n": len(r), "win": round(float((r > 0).mean()), 3) if len(r) else None,
                "mean_r": round(float(r.mean()), 3) if len(r) else None, "total_r": round(float(r.sum()), 1),
                "t": round(float(r.mean() / r.std(ddof=1) * np.sqrt(len(r))), 2) if len(r) > 2 else None,
                "avg_win": round(float(r[r > 0].mean()), 2) if (r > 0).any() else None,
                "avg_loss": round(float(r[r <= 0].mean()), 2) if (r <= 0).any() else None}

    def part(j, k):
        return j[(j["date"] >= per[k][0]) & (j["date"] <= per[k][1])]

    rows, adopted = [], []
    for f in cfg["filters"]:
        ok = True
        for s in J:
            d = part(J[s], "development")
            kept, rem = d[d[f]]["base_r"], d[~d[f]]["base_r"]
            ok &= bool((kept > 0).mean() > (d["base_r"] > 0).mean() and len(rem) and rem.mean() < kept.mean())
        if ok:
            adopted.append(f)
    exit_ok = all(
        (part(J[s], "development")["keep_stop_r"] > 0).mean() >= (part(J[s], "development")["base_r"] > 0).mean()
        and part(J[s], "development")["keep_stop_r"].mean() >= part(J[s], "development")["base_r"].mean() for s in J)
    col = "keep_stop_r" if exit_ok else "base_r"
    variants = {"halfway_be (base)": (None, "base_r"), "halfway_keep_stop": (None, "keep_stop_r")}
    variants.update({f"+{f}": (f, "base_r") for f in cfg["filters"]})
    variants["combined (adopted)"] = ("__adopted__", col)
    yearly = []
    for name, (f, c) in variants.items():
        for s, j in J.items():
            if f == "__adopted__":
                j = j[j[adopted].all(axis=1)] if adopted else j
            elif f:
                j = j[j[f]]
            for k in per:
                rows.append({"variant": name, "market": s, "period": k, **st(part(j, k)[c])})
            if f == "__adopted__":
                for y, g in j.groupby(pd.to_datetime(j["date"]).dt.year):
                    yearly.append({"market": s, "year": int(y), **st(g[c])})
    summary = {"label": cfg["label"], "adopted_filters": adopted, "exit_keep_stop_adopted": exit_ok, "table": rows, "yearly": yearly}
    (out / "summary.json").write_text(json.dumps(summary, indent=2, default=str))
    L = ["# ICT/SMT filters on the halfway-partial day-trading trades", "", "Experimental. HistData CFD, assumed spreads, net R.", "",
         f"Adopted filters (2018-2022 rule): {adopted}; keep-initial-stop exit adopted: {exit_ok}", "",
         "| Variant | Market | Period | Trades | Win% | Mean R | Total R | t | Avg win | Avg loss |", "|---|---|---|---|---|---|---|---|---|---|"]
    L += [f"| {r['variant']} | {r['market']} | {r['period']} | {r['n']} | {100*(r['win'] or 0):.1f} | {r['mean_r']} | {r['total_r']} | {r['t']} | {r['avg_win']} | {r['avg_loss']} |" for r in rows]
    L += ["", "## Combined by year", "", "| Market | Year | Trades | Win% | Mean R | Total R |", "|---|---|---|---|---|---|"]
    L += [f"| {y['market']} | {y['year']} | {y['n']} | {100*(y['win'] or 0):.1f} | {y['mean_r']} | {y['total_r']} |" for y in yearly]
    (out / "report.md").write_text("\n".join(L) + "\n")
    return out


# ---- session-range grid (forex round 3, pre-registered 2026-12-19) ----

def resample(df: pd.DataFrame, minutes: int) -> pd.DataFrame:
    """1-minute bars to N-minute bars (left-labelled); spread = the bar's maximum."""
    if minutes <= 1:
        return df
    r = df.resample(f"{minutes}min", label="left", closed="left")
    return pd.DataFrame({"open": r["open"].first(), "high": r["high"].max(), "low": r["low"].min(),
                         "close": r["close"].last(), "spread": r["spread"].max()}).dropna()


def _session_windows(spec: list, rr: float, bar_minutes: int = 1) -> list:
    """spec rows: [name, ref_start, ref_end, win_start, win_end, exit]."""
    out = []
    for name, rs, re_, ws, we, ex in spec:
        ref_min = (int(re_[:2]) * 60 + int(re_[3:])) - (int(rs[:2]) * 60 + int(rs[3:]))
        out.append({"name": name, "ref": [rs, re_], "window": [ws, we], "exit": ex, "rr_min": rr,
                    "min_ref_bars": int(0.75 * ref_min / bar_minutes), "session": name})
    return out


def run_grid(cfg: dict, out_root: Path = Path("results/ict")) -> Path:
    """Candidates = session-window set x minimum RR x exit. Selection on the development period only:
    a pair is eligible for a candidate if mean R > 0 and t >= min_t there; a candidate needs >= min_pairs
    eligible pairs and a pooled win rate >= min_win; choose the highest pooled t over its eligible pairs."""
    from arbbot.ict.run import _years
    dc = cfg["data"]
    h = hashlib.sha1(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:6]
    out = out_root / f"{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}-grid-{h}"
    out.mkdir(parents=True)
    per = {k: (pd.Timestamp(a).date(), pd.Timestamp(b).date()) for k, (a, b) in cfg["periods"].items()}
    slip = cfg["costs"]["slippage_spread_mult_on_stops"]
    dfs = {}
    for m in dc["symbols"]:
        if m.get("source") == "twelvedata":
            df = cem._twelvedata(m, dc)
        elif m.get("source") == "fxcm":   # measured bid/ask spread
            from arbbot.ict import fxcm
            df = fxcm.load(m["symbol"], dc["start"], dc["end"], Path("data/ict/fxcm"), tuple(m["price_range"]))
        else:
            df = histdata.load(m["symbol"], _years(dc), Path(dc["cache"]), m["assumed_spread"], tuple(m["price_range"]))
        df = df[(df.index >= pd.Timestamp(dc["start"], tz="UTC")) & (df.index < pd.Timestamp(dc["end"], tz="UTC") + pd.Timedelta(days=1))]
        dfs[m["symbol"]] = resample(df, cfg.get("bar_minutes", 1))

    def st(r):
        n = len(r)
        return {"n": n, "win": round(float((r > 0).mean()), 3) if n else None, "mean_r": round(float(r.mean()), 3) if n else None,
                "total_r": round(float(r.sum()), 1), "t": round(float(r.mean() / r.std(ddof=1) * np.sqrt(n)), 2) if n > 2 else None,
                "avg_win": round(float(r[r > 0].mean()), 2) if (r > 0).any() else None,
                "avg_loss": round(float(r[r <= 0].mean()), 2) if (r <= 0).any() else None}

    R, rows = {}, []
    for c in cfg["candidates"]:
        w = _session_windows(sum((cfg["window_sets"][k] for k in c["windows"].split("+")), []), c["rr"], cfg.get("bar_minutes", 1))
        for x in w:
            x["k_disp"] = c.get("k_disp", 1.5)
        for s, df in dfs.items():
            j = cem.journal(df, w, cfg["costs"]).reset_index(drop=True)
            if len(j) and c.get("min_risk_spreads"):   # stop at least k spreads wide (known when the order is placed)
                j = j[j["risk"] >= c["min_risk_spreads"] * j["spread_in"]].reset_index(drop=True)
            if not len(j):   # no trades for this pair (short replays)
                j = pd.DataFrame(columns=["date", "window", "net_r", "exit_time"])
            elif c["exit"] != "base":
                j["net_r"] = variant_r(df, j, cfg["exits"][c["exit"]], slip)
            R[(c["name"], s)] = j[["date", "window", "net_r", "exit_time"]]
            if cfg.get("dump_journal") and "fill_pos" in j:
                j.drop(columns=["fill_pos", "exit_pos", "order_pos"]).to_csv(out / f"journal_{c['name']}_{s}.csv", index=False)
            for k, (a, b) in per.items():
                rows.append({"candidate": c["name"], "market": s, "period": k, **st(j[(j["date"] >= a) & (j["date"] <= b)]["net_r"])})
    tab = pd.DataFrame(rows)
    sel, sc = cfg["selection"], []
    for c in cfg["candidates"]:
        d = tab[(tab.candidate == c["name"]) & (tab.period == "development")]
        pairs = d[(d["mean_r"] > 0) & (d["t"].fillna(0) >= sel["min_t"])]["market"].tolist()
        pooled = pd.concat([R[(c["name"], s)] for s in pairs]) if pairs else pd.DataFrame(columns=["date", "net_r"])
        a, b = per["development"]
        x = pooled[(pooled["date"] >= a) & (pooled["date"] <= b)]["net_r"] if len(pooled) else pd.Series(dtype=float)
        s_ = st(x)
        yrs = (per["development"][1] - per["development"][0]).days / 365.25
        ok = len(pairs) >= sel["min_pairs"] and (s_["win"] or 0) >= sel["min_win"] and s_["n"] / yrs >= sel.get("min_trades_per_year", 0)
        payoff = s_["avg_win"] / -s_["avg_loss"] if s_["avg_win"] and s_["avg_loss"] else 0.0
        ok = ok and payoff >= sel.get("min_payoff", 0)   # average win / average loss
        sc.append({"candidate": c["name"], "pairs": pairs, "eligible": ok, **{f"dev_{k}": v for k, v in s_.items()}})
    el = [x for x in sc if x["eligible"]]
    chosen = max(el, key=lambda x: x["dev_t"])["candidate"] if el else None
    yearly, pooled_rows = [], []
    if chosen:
        pairs = next(x["pairs"] for x in sc if x["candidate"] == chosen)
        for s in pairs:
            j = R[(chosen, s)]
            for y, g in j.groupby(pd.to_datetime(j["date"]).dt.year):
                yearly.append({"market": s, "year": int(y), **st(g["net_r"])})
        allj = pd.concat([R[(chosen, s)] for s in pairs])
        for k, (a, b) in per.items():
            pooled_rows.append({"period": k, **st(allj[(allj["date"] >= a) & (allj["date"] <= b)]["net_r"]),
                                "per_week": round(len(allj[(allj["date"] >= a) & (allj["date"] <= b)]) / (((b - a).days + 1) / 7), 1)})
    summary = {"label": cfg["label"], "selection": sc, "chosen": chosen, "pooled_chosen": pooled_rows, "table": rows, "yearly": yearly}
    (out / "summary.json").write_text(json.dumps(summary, indent=2, default=str))
    L = ["# Session-range grid", "", "Experimental. HistData CFD, assumed spreads, net R.", "", "## Selection (development only)", "",
         "| Candidate | Eligible pairs | Eligible | Dev trades | Dev win% | Dev mean R | Dev t |", "|---|---|---|---|---|---|---|"]
    L += [f"| {x['candidate']} | {','.join(x['pairs'])} | {x['eligible']} | {x['dev_n']} | {100*(x['dev_win'] or 0):.1f} | {x['dev_mean_r']} | {x['dev_t']} |" for x in sc]
    L += ["", f"Chosen: {chosen}", "", "## Chosen, pooled over its pairs", "", "| Period | Trades | Per week | Win% | Mean R | Total R | t | Avg win | Avg loss |", "|---|---|---|---|---|---|---|---|---|"]
    L += [f"| {r['period']} | {r['n']} | {r['per_week']} | {100*(r['win'] or 0):.1f} | {r['mean_r']} | {r['total_r']} | {r['t']} | {r['avg_win']} | {r['avg_loss']} |" for r in pooled_rows]
    L += ["", "## All candidates by pair", "", "| Candidate | Market | Period | Trades | Win% | Mean R | Total R | t |", "|---|---|---|---|---|---|---|---|"]
    L += [f"| {r['candidate']} | {r['market']} | {r['period']} | {r['n']} | {100*(r['win'] or 0):.1f} | {r['mean_r']} | {r['total_r']} | {r['t']} |" for r in rows]
    L += ["", "## Chosen by year", "", "| Market | Year | Trades | Win% | Mean R | Total R |", "|---|---|---|---|---|---|"]
    L += [f"| {y['market']} | {y['year']} | {y['n']} | {100*(y['win'] or 0):.1f} | {y['mean_r']} | {y['total_r']} |" for y in yearly]
    if cfg.get("monthly"):   # month-by-month table per candidate, pairs pooled and per pair
        for c in [c for c in cfg["candidates"] if not chosen or c["name"] == chosen]:   # chosen only, when there is one
            allj = pd.concat([R[(c["name"], s)].assign(pair=s) for s in dfs])
            if not len(allj):
                continue
            allj["month"] = pd.to_datetime(allj["date"]).dt.strftime("%Y-%m")
            L += ["", f"## Monthly: {c['name']}", "", "| Month | Trades | Wins | Win% | Total R | " + " | ".join(dfs) + " |",
                  "|---" * (5 + len(dfs)) + "|"]
            for mo, g in allj.groupby("month"):
                per_pair = [f"{g[g['pair'] == s]['net_r'].sum():+.1f}" for s in dfs]
                L.append(f"| {mo} | {len(g)} | {(g['net_r'] > 0).sum()} | {100 * (g['net_r'] > 0).mean():.0f} | "
                         f"{g['net_r'].sum():+.1f} | " + " | ".join(per_pair) + " |")
    if cfg.get("prop"):   # prop-firm challenge replay, all pairs pooled, per candidate
        from arbbot.ict import prop
        for c in cfg["candidates"]:
            L += ["", f"# {c['name']}"] + prop.report(pd.concat([R[(c["name"], s)] for s in dfs]), cfg["prop"])
    (out / "report.md").write_text("\n".join(L) + "\n")
    return out


# ---- learn from losses (forex round 4, pre-registered 2026-12-19) ----

def features(j: pd.DataFrame) -> pd.DataFrame:
    """Pre-trade rule columns (True = keep). Uses only what is known when the order is placed."""
    ft = pd.to_datetime(j["fill_time"].astype(str), utc=True).dt.tz_convert(NY)
    m, wd = ft.dt.hour * 60 + ft.dt.minute, ft.dt.weekday
    f = pd.DataFrame(index=j.index)
    f["risk_3sp"] = j["risk"] >= 3 * j["spread_in"]
    f["risk_5sp"] = j["risk"] >= 5 * j["spread_in"]
    f["daily_bias"] = j["bias_ok"].astype(bool)
    f["premium_discount"] = j["pd_ok"].astype(bool)
    f["ob_overlap"] = j["ob_ok"].astype(bool)
    f["amd"] = j["amd_ok"].astype(bool)
    f["no_monday"] = wd != 0
    f["no_friday"] = wd != 4
    f["fx_killzones"] = ((m >= 120) & (m < 300)) | ((m >= 420) & (m < 600))
    f["rr_ge_2"] = j["planned_rr"] >= 2.0
    return f


def run_learn(cfg: dict, out_root: Path = Path("results/ict")) -> Path:
    from arbbot.ict.run import _years
    dc = cfg["data"]
    h = hashlib.sha1(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:6]
    out = out_root / f"{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}-learn-{h}"
    out.mkdir(parents=True)
    per = {k: (pd.Timestamp(a).date(), pd.Timestamp(b).date()) for k, (a, b) in cfg["periods"].items()}
    w = daytrade.windows(60, "all", cfg["rr_min"])
    J = {}
    for m in dc["symbols"]:
        df = histdata.load(m["symbol"], _years(dc), Path(dc["cache"]), m["assumed_spread"], tuple(m["price_range"]))
        df = df[(df.index >= pd.Timestamp(dc["start"], tz="UTC")) & (df.index < pd.Timestamp(dc["end"], tz="UTC") + pd.Timedelta(days=1))]
        j = cem.journal(df, w, cfg["costs"]).reset_index(drop=True)
        j["net_r"] = variant_r(df, j, cfg["exit"], cfg["costs"]["slippage_spread_mult_on_stops"])
        J[m["symbol"]] = pd.concat([j, features(j)], axis=1)
        J[m["symbol"]].drop(columns=["fill_pos", "exit_pos", "order_pos"]).to_csv(out / f"journal_{m['symbol']}.csv", index=False)

    def part(j, k):
        return j[(j["date"] >= per[k][0]) & (j["date"] <= per[k][1])]

    def st(r):
        n = len(r)
        return {"n": n, "win": round(float((r > 0).mean()), 3) if n else None, "mean_r": round(float(r.mean()), 3) if n else None,
                "total_r": round(float(r.sum()), 1), "t": round(float(r.mean() / r.std(ddof=1) * np.sqrt(n)), 2) if n > 2 else None}

    lessons, adopted = [], []
    for f in cfg["rules"]:
        row, ok = {"rule": f}, True
        for s, j in J.items():
            d = part(j, "development")
            rem, kept = d[~d[f]]["net_r"], d[d[f]]["net_r"]
            row[s] = {"removed_n": len(rem), "removed_mean_r": round(float(rem.mean()), 3) if len(rem) else None,
                      "kept_win": round(float((kept > 0).mean()), 3) if len(kept) else None}
            ok &= bool(len(rem) >= cfg["min_removed"] and rem.mean() < 0 and (kept > 0).mean() >= (d["net_r"] > 0).mean())
        row["adopted"] = ok
        lessons.append(row)
        if ok:
            adopted.append(f)
    rows, pairs, yearly = [], [], []
    for s, j in J.items():
        jj = j[j[adopted].all(axis=1)] if adopted else j
        for name, x in (("all trades", j), ("learned rules", jj)):
            for k in per:
                rows.append({"variant": name, "market": s, "period": k, **st(part(x, k)["net_r"])})
        d = st(part(jj, "development")["net_r"])
        if d["n"] > 2 and d["mean_r"] > 0 and d["t"] >= cfg["min_t"]:
            pairs.append(s)
            for y, g in jj.groupby(pd.to_datetime(jj["date"]).dt.year):
                yearly.append({"market": s, "year": int(y), **st(g["net_r"])})
    pooled = []
    if pairs:
        allj = pd.concat([J[s][J[s][adopted].all(axis=1)] if adopted else J[s] for s in pairs])
        pooled = [{"period": k, **st(part(allj, k)["net_r"])} for k in per]
    summary = {"label": cfg["label"], "lessons": lessons, "adopted": adopted, "pairs": pairs, "pooled": pooled, "table": rows, "yearly": yearly}
    (out / "summary.json").write_text(json.dumps(summary, indent=2, default=str))
    syms = list(J)
    L = ["# Learn from losses", "", "Experimental. HistData CFD, assumed spreads, net R.", "", "## Lessons (2018-2022): removed trades' mean R by pair", "",
         "| Rule | " + " | ".join(syms) + " | Adopted |", "|---" * (len(syms) + 2) + "|"]
    L += [f"| {r['rule']} | " + " | ".join(f"{r[s]['removed_n']} / {r[s]['removed_mean_r']}" for s in syms) + f" | {r['adopted']} |" for r in lessons]
    L += ["", f"Adopted: {adopted}", f"Pairs passing 2018-2022 with the learned rules: {pairs}", "",
          "## Chosen pairs pooled", "", "| Period | Trades | Win% | Mean R | Total R | t |", "|---|---|---|---|---|---|"]
    L += [f"| {r['period']} | {r['n']} | {100*(r['win'] or 0):.1f} | {r['mean_r']} | {r['total_r']} | {r['t']} |" for r in pooled]
    L += ["", "## By pair", "", "| Variant | Market | Period | Trades | Win% | Mean R | Total R | t |", "|---|---|---|---|---|---|---|---|"]
    L += [f"| {r['variant']} | {r['market']} | {r['period']} | {r['n']} | {100*(r['win'] or 0):.1f} | {r['mean_r']} | {r['total_r']} | {r['t']} |" for r in rows]
    L += ["", "## Chosen pairs by year", "", "| Market | Year | Trades | Win% | Mean R | Total R |", "|---|---|---|---|---|---|"]
    L += [f"| {y['market']} | {y['year']} | {y['n']} | {100*(y['win'] or 0):.1f} | {y['mean_r']} | {y['total_r']} |" for y in yearly]
    (out / "report.md").write_text("\n".join(L) + "\n")
    return out
