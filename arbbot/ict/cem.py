"""Complete Entry Model (CEM): the ICT course's six-step model built on the Silver Bullet engine,
with a trade journal and a pre-registered rule for learning from losses. [Experimental]

Base trades: the strict Silver Bullet sequence (sweep of the previous hour's range, close back,
structure shift on displacement, FVG entry, stop beyond the sweep, target the opposite side of
the range, reward-to-risk >= 2) in three kill-zone hours: London 03-04, NY AM 10-11, NY PM 14-15.

Each trade is journaled with the course's context checks, all known at the fill time:
- bias:  daily structure of the two previous NY days (HH and HL = up, LH and LL = down); aligned
         if the trade goes with it (course ch 7-8, 15).
- pd:    entry in the discount half (longs) or premium half (shorts) of the previous day's range
         (ch 9).
- ob:    the last opposing candle before the displacement overlaps the FVG (OB + FVG, ch 17-18).
- rr3:   planned reward-to-risk >= 3 (ch 26).
- amd:   London manipulated the Asia range in the trade's direction (ch 24); not known before
         06:00 NY, so London-window trades get no AMD tag.
- after_loss: an earlier trade the same day lost (daily loss limit, ch 30).

Learning from losses (fixed before any result was seen): on the development period only, each
candidate rule removes one group of trades. A rule is kept only if the removed trades lost money
(mean net R < 0) on BOTH indices. The kept rules are stacked into the final model, frozen in the
config, and the holdout period is evaluated once. Every candidate rule counts as a trial.

shortcut: filters are applied to the trades the engine took; a filtered-out setup is not replaced
by a later one in the same window. Moving the filters inside the setup search would fix that.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from arbbot.ict import amd, detect, histdata, silver_bullet as sb

RULES = {   # rule name -> journal column; the rule keeps trades where the column is True
    "bias_aligned": "bias_ok", "premium_discount": "pd_ok", "ob_fvg_overlap": "ob_ok",
    "rr_at_least_3": "rr3_ok", "amd_aligned": "amd_ok", "stop_after_daily_loss": "no_prior_loss",
    "skip_london": "not_london", "skip_am": "not_am", "skip_pm": "not_pm",
}


def daily_context(df: pd.DataFrame) -> pd.DataFrame:
    """Per full NY trading day: its high/low and its structure versus the day before (+1 HH and HL,
    -1 LH and LL, else 0). A trade on date d uses the row of the last full day before d."""
    ny = detect.ny_index(df)
    g = df.groupby(ny.date).agg(high=("high", "max"), low=("low", "min"), n=("close", "size"))
    g = g[g["n"] >= 600]                     # full trading days only
    ph, pl = g["high"].shift(1), g["low"].shift(1)
    bias = np.where((g["high"] > ph) & (g["low"] > pl), 1, np.where((g["high"] < ph) & (g["low"] < pl), -1, 0))
    return pd.DataFrame({"prev_high": g["high"], "prev_low": g["low"], "bias": bias}, index=g.index)


def _ob_overlap(o, c, h, l, order_pos: int, side: int, zlo: float, zhi: float) -> bool:
    """Last opposing candle among the 15 bars before the FVG's middle candle overlaps [zlo, zhi]."""
    for k in range(order_pos - 2, max(order_pos - 17, -1), -1):
        if (side == 1 and c[k] < o[k]) or (side == -1 and c[k] > o[k]):
            return h[k] >= zlo and l[k] <= zhi
    return False


def journal(df: pd.DataFrame, windows: list[dict], costs: dict) -> pd.DataFrame:
    """All base trades for one market, one journal row each, with context tags and net R."""
    med = float(df["spread"].median())
    parts = []
    for w in windows:
        p = sb.SBParams(window=tuple(w["window"]), ref=tuple(w["ref"]), exit=w["exit"], variant="strict",
                        min_ref_bars=w.get("min_ref_bars", 45), rr_min=w.get("rr_min", 2.0), k_disp=w.get("k_disp", 1.5))
        tr = sb.run(df, p)
        if len(tr):
            parts.append(tr.assign(window=w["name"], session=w.get("session", w["name"])))
    if not parts:
        return pd.DataFrame()
    tr = pd.concat(parts).sort_values("fill_time").reset_index(drop=True)
    tr["net_r"] = sb.net_r(tr, costs["slippage_spread_mult_on_stops"], costs["commission_bps_per_side"], med)
    ctx = daily_context(df)
    ctx_idx = pd.Index(ctx.index)
    # searchsorted (left) - 1 = last full day strictly before d: no same-day information.
    prev = [ctx.iloc[ctx_idx.searchsorted(d) - 1] if ctx_idx.searchsorted(d) > 0 else None for d in tr["date"]]
    tr["bias"] = [r["bias"] if r is not None else 0 for r in prev]
    mid = [(r["prev_high"] + r["prev_low"]) / 2 if r is not None else np.nan for r in prev]
    tr["bias_ok"] = tr["bias"] == tr["dir"]
    tr["pd_ok"] = [(d == 1 and e < m) or (d == -1 and e > m) for d, e, m in zip(tr["dir"], tr["entry"], mid)]
    O, H, L, C = (df[k].to_numpy() for k in ("open", "high", "low", "close"))
    tr["ob_ok"] = [_ob_overlap(O, C, H, L, int(r.order_pos), int(r.dir), min(r.entry, r.zone_far), max(r.entry, r.zone_far))
                   for r in tr.itertuples()]
    tr["planned_rr"] = (tr["target"] - tr["entry"]).abs() / tr["risk"]
    tr["rr3_ok"] = tr["planned_rr"] >= 3
    days = amd.classify_days(df, amd.AMDParams())
    kinds = days.set_index("date")["kind"] if len(days) else pd.Series(dtype=object)   # no Asia session (ETFs)
    am_sign = tr["date"].map(kinds).map({"bull": 1, "bear": -1}).fillna(0)
    # Fills before 06:00 NY come before the AMD label is known (manipulation runs to 05:00 + 60 min close-back).
    london = (pd.to_datetime(tr["fill_time"].astype(str), utc=True).dt.tz_convert(detect.NY).dt.hour < 6).to_numpy()
    tr["amd_ok"] = london | (am_sign == tr["dir"])
    tr["amd_tag"] = np.where(london, "n/a", tr["date"].map(kinds).fillna("none"))
    tr["no_prior_loss"] = no_prior_loss(tr)
    tr["not_london"], tr["not_am"], tr["not_pm"] = (tr["session"] != x for x in ("london", "am", "pm"))
    tr["lesson"] = [_lesson(r) for r in tr.itertuples()]
    return tr


def _lesson(r) -> str:
    if r.net_r >= 0:
        return "win" if r.net_r > 0 else "flat"
    why = [t for t, ok in (("against daily bias", r.bias_ok), ("wrong half of range", r.pd_ok),
                           ("no OB+FVG overlap", r.ob_ok), ("RR below 3", r.rr3_ok),
                           ("against AMD", r.amd_ok), ("after a loss today", r.no_prior_loss)) if not ok]
    return f"loss ({r.reason}): " + (", ".join(why) if why else "all checks passed; the setup simply failed")


def stats(r: pd.Series, years: float) -> dict:
    n = len(r)
    if n == 0:
        return {"n": 0}
    se = r.std(ddof=1) / np.sqrt(n) if n > 1 else np.nan
    cum = r.cumsum()
    return {"n": n, "per_year": round(n / years, 1), "win_rate": round(float((r > 0).mean()), 3),
            "mean_r": round(float(r.mean()), 3), "total_r": round(float(r.sum()), 1),
            "t": round(float(r.mean() / se), 2) if n > 1 and se > 0 else None,
            "max_dd_r": round(float((cum - cum.cummax()).min()), 1)}


def learn(dev: dict[str, pd.DataFrame]) -> tuple[list[str], list[dict]]:
    """The pre-registered rule: keep a rule if the trades it removes lost money on every market."""
    rows, kept = [], []
    for rule, col in RULES.items():
        removed = {m: j.loc[~j[col], "net_r"] for m, j in dev.items()}
        ok = all(len(x) > 0 and x.mean() < 0 for x in removed.values())
        rows.append({"rule": rule, **{f"{m}_removed_n": len(x) for m, x in removed.items()},
                     **{f"{m}_removed_mean_r": round(float(x.mean()), 3) if len(x) else None for m, x in removed.items()},
                     "kept": ok})
        if ok:
            kept.append(rule)
    return kept, rows


def no_prior_loss(tr: pd.DataFrame) -> np.ndarray:
    """True if no trade on the same date had already closed at a loss when this one filled."""
    ft, et = pd.to_datetime(tr["fill_time"].astype(str), utc=True), pd.to_datetime(tr["exit_time"].astype(str), utc=True)
    out = np.ones(len(tr), bool)
    for _, idx in tr.groupby("date").indices.items():
        for i in idx:
            out[i] = not any(tr["net_r"].iat[k] < 0 and et.iat[k] <= ft.iat[i] for k in idx if k != i)
    return out


def apply(j: pd.DataFrame, rules: list[str]) -> pd.DataFrame:
    keep = np.ones(len(j), bool)
    for rule in rules:
        keep &= j[RULES[rule]].to_numpy()
    out = j[keep].copy()
    if "stop_after_daily_loss" in rules:   # recompute after the other filters: only taken trades count
        out = out[no_prior_loss(out.reset_index(drop=True))]
    return out


def run(cfg: dict, out_root: Path = Path("results/ict")) -> Path:
    dc = cfg["data"]
    from arbbot.ict.run import _years   # local import: run imports this module
    h = hashlib.sha1(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:6]
    out = out_root / f"{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}-cem-{h}"
    out.mkdir(parents=True)
    per = {k: (pd.Timestamp(a).date(), pd.Timestamp(b).date()) for k, (a, b) in cfg["periods"].items()}
    js = {}
    for m in dc["symbols"]:
        df = (_twelvedata(m, dc) if dc["source"] == "twelvedata" else
              histdata.load(m["symbol"], _years(dc), Path(dc["cache"]), m["assumed_spread"], tuple(m["price_range"])))
        df = df[(df.index >= pd.Timestamp(dc["start"], tz="UTC")) & (df.index < pd.Timestamp(dc["end"], tz="UTC") + pd.Timedelta(days=1))]
        j = journal(df, cfg["windows"], cfg["costs"])
        j.insert(0, "market", m["symbol"])
        js[m["symbol"]] = j
    def part(j, k):
        a, b = per[k]
        return j[(j["date"] >= a) & (j["date"] <= b)]
    def yrs(k):
        return (per[k][1] - per[k][0]).days / 365.25
    dev = {m: part(j, "development") for m, j in js.items()}
    kept, rule_rows = learn(dev)
    frozen = cfg.get("frozen_rules")
    summary = {"label": cfg["label"], "config": cfg, "learned_rules": kept, "rule_table": rule_rows,
               "frozen_rules": frozen, "results": {}}
    periods = ["development"] + (["holdout"] if frozen is not None else [])
    for m, j in js.items():
        for k in periods:
            pj = part(j, k)
            final = apply(pj, frozen if frozen is not None else kept)
            summary["results"][f"{m} {k}"] = {"base": stats(pj["net_r"], yrs(k)), "final": stats(final["net_r"], yrs(k)),
                                              "base_by_window": {w: stats(g["net_r"], yrs(k)) for w, g in pj.groupby("window")}}
        jj = j if frozen is not None else part(j, "development")   # holdout rows stay unwritten until frozen
        jj.assign(taken=jj.index.isin(apply(jj, frozen if frozen is not None else kept).index)).drop(
            columns=["fill_pos", "exit_pos", "order_pos"]).to_csv(out / f"journal_{m}.csv", index=False)
    (out / "summary.json").write_text(json.dumps(summary, indent=2, default=str))
    (out / "report.md").write_text(report(summary, js, dev, part))
    return out


def _twelvedata(m: dict, dc: dict) -> pd.DataFrame:
    """1-minute US-session bars from Twelve Data (key from env only), fetched a week per request
    to stay under the 5000-bar page; times are requested in New York wall-clock."""
    from arbbot import twelvedata   # shared, strategy-neutral data client
    parts = []
    interval = m.get("interval", "1min")
    step = {"1min": 7, "5min": 21}[interval]   # stays under the 5000-bar page for 24-hour markets
    # Chunks are aligned to a fixed epoch so complete ones can be reused from the Actions cache (data/ is gitignored).
    epoch, start, end = pd.Timestamp("2000-01-03"), pd.Timestamp(dc["start"]), pd.Timestamp(dc["end"])
    first = epoch + pd.Timedelta(days=step * ((start - epoch).days // step))
    cache, last_err = Path("data/ict/twelvedata"), None
    for a in pd.date_range(first, end, freq=f"{step}D"):
        b = a + pd.Timedelta(days=step)
        f = cache / f"{m['symbol'].replace('/', '')}_{interval}_{a:%Y%m%d}.csv"
        if f.exists():
            parts.append(pd.read_csv(f, index_col=0, parse_dates=True))
            continue
        try:
            x = twelvedata.fetch_prices(m["symbol"], f"{a:%Y-%m-%d}", f"{b:%Y-%m-%d}", interval=interval, adjust="none",
                                        timezone=detect.NY)   # gold/FX default to UTC otherwise
        except twelvedata.TwelveDataError as e:
            if "credits" in str(e):   # never run a backtest on silently missing weeks
                raise
            last_err = e
            continue   # a week with no bars (holiday) is not an error
        parts.append(x)
        if b < pd.Timestamp.now() - pd.Timedelta(days=2):   # only complete chunks are cached
            cache.mkdir(parents=True, exist_ok=True)
            x.to_csv(f)
    if not parts:
        raise RuntimeError(f"{m['symbol']}: no Twelve Data bars ({last_err})")
    df = pd.concat(parts).sort_index()
    df = df[~df.index.duplicated()][["open", "high", "low", "close"]]
    df.index = df.index.tz_localize(detect.NY, ambiguous="NaT", nonexistent="NaT").tz_convert("UTC")
    df = df[df.index.notna()]
    med = float(df["close"].median())
    if not m["price_range"][0] <= med <= m["price_range"][1]:
        raise ValueError(f"{m['symbol']}: median price {med} outside {m['price_range']}")
    df["spread"] = float(m["assumed_spread"])   # assumed constant, not measured
    return df


def report(s: dict, js, dev, part) -> str:
    L = ["# Complete Entry Model (CEM): ICT course model + Silver Bullet + AMD", "",
         "Experimental. HistData CFD bars, ASSUMED spreads, net of costs. R = risk per trade.", "",
         "## Learning from losses (development period only)", "",
         "A rule is kept only if the trades it removes lost money on every market.", "",
         "| Rule | " + " | ".join(f"{m} removed n | {m} removed mean R" for m in dev) + " | Kept |",
         "|---|" + "---|---|" * len(dev) + "---|"]
    for r in s["rule_table"]:
        L.append(f"| {r['rule']} | " + " | ".join(f"{r[f'{m}_removed_n']} | {r[f'{m}_removed_mean_r']}" for m in dev)
                 + f" | {'yes' if r['kept'] else 'no'} |")
    L += ["", f"Learned rules: {s['learned_rules']}. Frozen rules in config: {s['frozen_rules']}.", "",
          "## Results (net R)", "", "'final' on the development period is in-sample (its rules were learned there); only the holdout tests it.", "", "| Market, period | Model | Trades | /yr | Win% | Mean R | Total R | t | Max DD R |",
          "|---|---|---|---|---|---|---|---|---|"]
    for k, v in s["results"].items():
        for name in ("base", "final"):
            x = v[name]
            if x["n"]:
                L.append(f"| {k} | {name} | {x['n']} | {x['per_year']} | {100*x['win_rate']:.1f} | {x['mean_r']} | {x['total_r']} | {x['t']} | {x['max_dd_r']} |")
        for w, x in v["base_by_window"].items():
            if x["n"]:
                L.append(f"| {k} | base {w} | {x['n']} | {x['per_year']} | {100*x['win_rate']:.1f} | {x['mean_r']} | {x['total_r']} | {x['t']} | {x['max_dd_r']} |")
    L += ["", "## Loss lessons (development): how often each failed check appears in losing trades", ""]
    for m, j in dev.items():
        losses = j[j["net_r"] < 0]
        tags = pd.Series([t for x in losses["lesson"] for t in x.split(": ", 1)[1].split(", ")]).value_counts()
        L.append(f"- {m}: {len(losses)} losses of {len(j)} trades. " + "; ".join(f"{k}: {v}" for k, v in tags.items()))
    return "\n".join(L) + "\n"
