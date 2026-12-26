"""Daily "buy the discount" swing models on index CFDs and a mark-to-market prop-challenge replay. [Experimental]

The notes' higher-timeframe ideas on daily bars. Long side (shorts are longs on mirrored prices), decided once a day
from the bar that closes 10 minutes before the cash close, filled at the next 1-minute open:
  bias     close above its 200-day average
  entry    discount: close in the bottom 20% of the day's range
           sweep:    traded below yesterday's low and closed back above it
           cisd:     sweep of yesterday's low after a down day, closing above that day's open
           rsi2:     2-day RSI under 10 (plain non-ICT baseline)
  exit     decision close above yesterday's high (opposing liquidity), max_days, or a hard stop stop_atr x ATR(14)
One position per market. Costs: one spread per round trip, slip_mult spreads on stops, overnight financing per
calendar night (assumed annual rate on the full position value).

The replay marks open trades to market: each day's worst point is the SUM of every position's worst point that day,
which overstates the loss when they do not bottom together. A day is 17:00 to 17:00 New York.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from arbbot.ict import prop_models as pm


def day_bars(x: dict) -> pd.DataFrame:
    """One row per full cash session: decision bar index k and open/high/low/close up to that bar."""
    if x.get("daily"):                                     # bars are whole days: decide at the close, fill at the next open
        return pd.DataFrame({"date": x["date"], "k": np.arange(len(x["o"])), **{q: x[q] for q in "ohlc"}})
    s0, s1 = x["session"]
    rows = []
    if tf := x.get("bar_min"):                             # several bars a session; k is each bar's last minute
        for a, b in pm.day_slices(x):
            edge = a + np.searchsorted(x["min"][a:b], np.arange(s0, s1 + 1, tf))
            for i, q in zip(edge[:-1], edge[1:]):
                if q - i >= 0.8 * tf and q < len(x["o"]):
                    rows.append((x["date"][a], q - 1, x["o"][i], x["h"][i:q].max(), x["l"][i:q].min(), x["c"][q - 1]))
        return pd.DataFrame(rows, columns=["date", "k", "o", "h", "l", "c"])
    for a, b in pm.day_slices(x):
        i, k = a + np.searchsorted(x["min"][a:b], s0), a + np.searchsorted(x["min"][a:b], s1 - 10) - 1
        if k - i < (s1 - s0) * 0.8 or k + 1 >= len(x["o"]):
            continue
        rows.append((x["date"][a], k, x["o"][i], x["h"][i:k + 1].max(), x["l"][i:k + 1].min(), x["c"][k]))
    return pd.DataFrame(rows, columns=["date", "k", "o", "h", "l", "c"])


def _features(d: pd.DataFrame, trend_bars: int = 200) -> pd.DataFrame:
    pc = d["c"].shift()
    tr = np.maximum(d["h"], pc) - np.minimum(d["l"], pc)
    g = d["c"].diff()
    up, dn = (g.clip(lower=0).ewm(alpha=0.5, adjust=False).mean(), (-g).clip(lower=0).ewm(alpha=0.5, adjust=False).mean())
    swept = (d["l"] < d["l"].shift()) & (d["c"] > d["l"].shift())
    return pd.DataFrame({"atr": tr.rolling(14).mean(), "bias": d["c"] > d["c"].rolling(trend_bars).mean(), "exit": d["c"] > d["h"].shift(),
                         "discount": (d["c"] - d["l"]) < 0.2 * (d["h"] - d["l"]), "sweep": swept,
                         "cisd": swept & (pc < d["o"].shift()) & (d["c"] > d["o"].shift()), "rsi2": up < dn / 9, "rsi2_5": up < dn / 19, "rsi2_25": up < dn / 3,
                         "don20": d["c"] > d["h"].rolling(20).max().shift(), "don55": d["c"] > d["h"].rolling(55).max().shift(),
                         "low10": d["c"] < d["l"].rolling(10).min().shift(), "low20": d["c"] < d["l"].rolling(20).min().shift(),
                         # one weekday left in the month after this one (weekdays are known in advance, holidays ignored)
                         "tom": [np.busday_count(q, np.datetime64(q, "M") + np.timedelta64(1, "M")) == 2 for q in d["date"].to_numpy().astype("datetime64[D]")],
                         "never": False})


def swing(x: dict, c: dict, costs: dict) -> pd.DataFrame:
    rows = []
    for side in ((1,) if c["side"] == "long" else (1, -1)):
        z = x if side == 1 else pm.mirror(x)
        d = day_bars(z)
        f, k = _features(d, c.get("trend_bars", 200)), d["k"].to_numpy()
        go = ((f["bias"] | (not c.get("bias", True))) & f[c["entry"]] & f["atr"].notna()).to_numpy()
        out, atr = f[c.get("exit", "exit")].to_numpy(), f["atr"].to_numpy()
        i, n = 0, len(d)
        while i < n - 1:
            if not go[i]:
                i += 1
                continue
            a = k[i] + 1
            entry, risk = z["o"][a], c["stop_atr"] * atr[i]
            stop, why = entry - risk, None
            j = i
            while why is None and j < n - 1:
                j += 1
                lo = (k[j - 1] if j > i + 1 else k[i]) + 1
                hit = np.flatnonzero(z["l"][lo:k[j] + 1] <= stop)
                if len(hit):
                    e = lo + hit[0]
                    px, why = min(stop, z["o"][e]), "stop"
                elif (out[j] or j - i >= c["max_days"]) and k[j] + 1 < len(z["o"]):
                    e = k[j] + 1
                    px, why = z["o"][e], "target" if out[j] else "time"
            if why is None:                                # still open at the end of the data: valued at the last close
                e = k[n - 1]
                px, why = z["c"][e], "end"
            nights = (x["date"][e] - x["date"][a]).days
            sp = z["spread"][a]
            fin = nights / 365 * costs["finance_long" if side == 1 else "finance_short"] * abs(entry)
            gross = (px - entry) / risk
            rows.append({"date": d["date"][i], "dir": side, "a": a, "e": e, "fill_time": x["ny"][a], "exit_time": x["ny"][e],
                         "entry": side * entry, "exit": side * px, "risk": risk, "reason": why, "gross_r": gross,
                         "net_r": gross - (sp + fin + (costs["slip_mult"] * sp if why == "stop" else 0)) / risk})
            i = j                                          # the exit day's own signal may open the next trade
    return pd.DataFrame(rows, columns=["date", "dir", "a", "e", "fill_time", "exit_time", "entry", "exit", "risk", "reason", "gross_r", "net_r"])


def mark(tr: pd.DataFrame, x: dict) -> pd.DataFrame:
    """Per trading day: pnl (change in open plus closed R) and low (worst point from the day's start, in R)."""
    day = pd.DatetimeIndex(pd.to_datetime(x["t"], utc=True)).tz_convert("America/New_York") + pd.Timedelta(hours=7)
    day = day.tz_localize(None).normalize().to_numpy()
    pos = {t: i for i, t in enumerate(x["t"])} if "a" not in tr else None
    rows = []
    for r in tr.itertuples():
        a, e = (r.a, r.e) if pos is None else (pos[pd.Timestamp(r.fill_time).value], pos[pd.Timestamp(r.exit_time).value])
        dd, prev = day[a:e + 1], 0.0
        cut = np.r_[0, np.flatnonzero(dd[1:] != dd[:-1]) + 1, len(dd)]
        worst = x["l"] if r.dir == 1 else -x["h"]
        for p, q in zip(cut[:-1], cut[1:]):
            last = q == len(dd)
            w = (worst[a + p:a + q - last].min(initial=np.inf) - r.dir * r.entry) / r.risk
            end = r.net_r if last else (r.dir * (x["c"][a + q - 1] - r.entry)) / r.risk
            rows.append((dd[p], end - prev, min(w, end) - prev))
            prev = end
    return pd.DataFrame(rows, columns=["day", "pnl", "low"]).assign(low=lambda q: q["low"].clip(upper=0)).groupby("day").sum()


def challenge(d: pd.DataFrame, rules: dict, risk: float, start=None, end=None, horizon: int | None = None) -> dict:
    """Replay from every Monday on. pass is a share of ALL starts, so unfinished attempts count as not passed.
    With a horizon (calendar days) only starts with that much data left count, and slower results are "unfinished"."""
    d = d.loc[start:end]
    days, pnl, low = d.index, d["pnl"].to_numpy() * risk, d["low"].to_numpy() * risk
    out, took = [], []
    trail = rules.get("trailing_max_loss")
    for s in pd.date_range(days[0], days[-1], freq="W-MON"):
        if horizon and s + pd.Timedelta(days=horizon) > days[-1]:
            break
        i, res = days.searchsorted(s), "pass"
        for ph in rules["phases"]:
            bal, peak, best, n, res = 100.0, 100.0, 0.0, 0, "unfinished"
            while i < len(pnl):
                floor = min(100.0, peak - trail) if trail else 100.0 - rules["max_loss"]
                if low[i] <= -rules["daily_loss"]:
                    res = "daily"
                elif bal + low[i] <= floor:
                    res = "max"
                bal += pnl[i]; peak = max(peak, bal); best = max(best, pnl[i]); n += 1; i += 1
                if res != "unfinished":
                    break
                if bal - 100 >= ph["target"] and n >= rules.get("min_days", 0) and best <= rules.get("consistency", 9) * (bal - 100):
                    res = "pass"
                    break
            if res != "pass":
                break
        if horizon and res != "unfinished" and (days[i - 1] - s).days > horizon:
            res = "unfinished"
        out.append(res)
        if res == "pass":
            took.append((days[i - 1] - s).days)
    o = pd.Series(out)
    return {"starts": len(o), **{k: round(100 * float((o == k).mean()), 1) for k in ("pass", "daily", "max", "unfinished")},
            "median_calendar_days": float(np.median(took)) if took else None}


def daily_context(df: pd.DataFrame, spread_frac: float) -> dict:
    t = pd.DatetimeIndex(df.index).tz_localize(None).normalize().tz_localize("America/New_York") + pd.Timedelta(hours=12)
    x = {k[0]: df[k].astype(float).to_numpy() for k in ("open", "high", "low", "close")}
    nan = np.full(len(df), np.nan)
    return {**x, "date": np.array(t.date), "t": t.tz_convert("UTC").as_unit("ns").asi8, "ny": t, "spread": x["c"] * spread_frac,
            "sh": nan, "sl": nan, "trend": nan, "daily": True}


def run_etf(cfg: dict):
    """The frozen swing rule on US index ETF daily bars before the one-minute data starts."""
    from pathlib import Path
    from arbbot.twelvedata import fetch_prices
    e, c, parts, marks, drift, hold = cfg["etf"], cfg["frozen"], [], [], {}, 3
    L = [f"# Frozen swing rule on US index ETF daily bars, first available day to {e['end']}\n", cfg["label"], "",
         "| ETF | First bar | Bars | Stats |", "|---|---|---|---|"]
    for s in e["symbols"]:
        df = fetch_prices(s, "1993-01-01", e["end"])
        x = daily_context(df, e["spread_frac"])
        j = swing(x, c, cfg["costs"]).assign(market=s)
        marks.append(mark(j, x))
        f = _features(day_bars(x)); o = pd.Series(x["o"])
        drift[s] = float(((o.shift(-1 - hold) - o.shift(-1)) / (c["stop_atr"] * f["atr"]))[f["bias"]].mean())
        parts.append(j)
        L.append(f"| {s} | {df.index[0]} | {len(df)} | {pm.st(j)} |")
    j = pd.concat(parts); s = pm.st(j)
    L += ["", f"Pooled: {s}", f"Confirmed: {s['net'] > 0 and s['t'] >= cfg['confirm_t']}", "", "| Year | Trades | Win% | Total R |", "|---|---|---|---|"]
    L += [f"| {y} | {len(g)} | {100 * (g['net_r'] > 0).mean():.0f} | {g['net_r'].sum():.1f} |" for y, g in j.groupby(pd.to_datetime(j["date"]).dt.year)]
    if "prop" in cfg:
        J, d = j, pd.concat(marks).groupby(level=0).sum()
        L += ["", "| ETF | Period | Stats |", "|---|---|---|"]
        cut = lambda q, p: q[(pd.to_datetime(q["date"]) >= p[0]) & (pd.to_datetime(q["date"]) <= p[1])]
        L += [f"| {s} | {k} | {pm.st(cut(g, p))} |" for k, p in cfg["periods"].items() for s, g in [*J.groupby("market"), ("all", J)]]
        L += ["", f"Same exposure, random timing (mean gross R of holding {hold} sessions from every long-bias day): " + ", ".join(f"{k} {v:.3f}" for k, v in drift.items()),
              "", "| Rules | Risk % | Period | Starts | Pass % | Fail daily % | Fail max % | Unfinished % | Median calendar days | Pass % with no edge |", "|---|---|---|---|---|---|---|---|---|---|"]
        for rules in cfg["prop"]["rule_sets"]:
            for rk in cfg["prop"]["risk_pct"]:
                for k, p in cfg["periods"].items():
                    q, w = challenge(d, rules, rk, *p), d.loc[p[0]:p[1]]
                    z = challenge(w.assign(pnl=w["pnl"] - w["pnl"].mean()), rules, rk)
                    L.append(f"| {rules['name']} | {rk} | {k} | {q['starts']} | {q['pass']} | {q['daily']} | {q['max']} | {q['unfinished']} | {q['median_calendar_days']} | {z['pass']} |")
    out = Path(cfg.get("out", "results/ict/prop4-etf")); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L) + "\n")
    return out


def _market(args):
    """Everything for one market (runs in its own process)."""
    m, cfg = args
    from pathlib import Path
    from arbbot.ict import histdata
    from arbbot.ict.run import _years
    dc = cfg["data"]
    df = histdata.load(m["symbol"], _years({**dc, "end": m.get("end", dc["end"])}), Path(dc["cache"]), m["assumed_spread"], tuple(m["price_range"]))
    x = pm.context(df, m["tz"], tuple(m["session"]))
    out = {}
    for c in cfg.get("candidates", [cfg.get("frozen")]) + [cfg[k] for k in ("frozen_intraday",) if k in cfg]:
        j = swing(x, c, cfg["costs"]) if "entry" in c else pm.momentum(df, c, cfg["costs"], x)
        out[c["name"]] = (j.assign(market=m["symbol"]), mark(j, x))
    d = day_bars(x)
    return m["symbol"], out, {"sessions": len(d), "first": d["date"].iloc[0], "last": d["date"].iloc[-1]}


def run(cfg: dict, out_root=None):
    import hashlib, json
    from concurrent.futures import ProcessPoolExecutor
    from datetime import datetime, timezone
    from pathlib import Path
    with ProcessPoolExecutor(3) as ex:
        res = list(ex.map(_market, [(m, cfg) for m in cfg["data"]["symbols"]]))
    per = {k: tuple(pd.Timestamp(v) for v in q) for k, q in cfg["periods"].items()}
    cut = lambda j, k: j[(pd.to_datetime(j["date"]) >= per[k][0]) & (pd.to_datetime(j["date"]) <= per[k][1])]
    J = {c: pd.concat([r[1][c][0] for r in res]) for c in res[0][1]}
    D = {c: pd.concat([r[1][c][1] for r in res]).groupby(level=0).sum() for c in J}
    L = [f"# Prop search round 3\n\n{cfg['label']}\n", "| Market | Sessions | First | Last |", "|---|---|---|---|"]
    L += [f"| {s} | {i['sessions']} | {i['first']} | {i['last']} |" for s, _, i in res]
    L += ["", "## Development only", "", "| Candidate | Trades | Win% | Gross R | Net R | Total R | t (daily) | Markets positive |", "|---|---|---|---|---|---|---|---|"]
    sel, ok = cfg["selection"], []
    for c in cfg["candidates"]:
        j = cut(J[c["name"]], "development"); s = pm.st(j)
        good = int((j.groupby("market")["net_r"].sum() > 0).sum())
        L.append(f"| {c['name']} | {s['n']} | {s.get('win')} | {s.get('gross')} | {s.get('net')} | {s.get('total')} | {s.get('t')} | {good}/{len(res)} |")
        if s.get("t", -9) >= sel["min_t"] and good >= sel["min_markets"] and s["win"] >= sel["min_win"] and s["n"] >= sel["min_trades"]:
            ok.append((s["t"], c["name"]))
    best = max(ok)[1] if ok else None
    L += ["", f"Chosen: {best}", "", "## Frozen intraday momentum on data it was not chosen on", "", "| Market | Period | Stats |", "|---|---|---|"]
    fz = cfg["frozen_intraday"]["name"]
    for s, o, _ in res:
        for k in ("early", "development", "holdout"):
            L.append(f"| {s} | {k} | {pm.st(cut(o[fz][0], k))} |")
    unseen = pd.concat([cut(o[fz][0], "early") if s in cfg["frozen_seen_markets"] else o[fz][0] for s, o, _ in res])
    fs = pm.st(unseen)
    use = [fz] if fs["net"] > 0 and fs["t"] >= sel["confirm_t"] else []
    L += ["", f"All unseen data: {fs}. Confirmed: {bool(use)}"]
    if best:
        L += ["", f"## {best}: holdout (read once)", "", "| Period | Stats |", "|---|---|"]
        L += [f"| {k} | {pm.st(cut(J[best], k))} |" for k in ("development", "holdout", "recent")]
        L += [f"| holdout {s} | {pm.st(cut(o[best][0], 'holdout'))} |" for s, o, _ in res]
        h, r = pm.st(cut(J[best], "holdout")), pm.st(cut(J[best], "recent"))
        passed = h["net"] > 0 and h["t"] >= sel["confirm_t"] and r["net"] > 0
        L.append(f"\nConfirmed: {passed}")
        use += [best] if passed else []
    if use:
        d = pd.concat([D[c] for c in use]).groupby(level=0).sum()
        L += ["", f"## Challenge replay, open trades marked to market: {' + '.join(use)}", "",
              "| Rules | Risk % | Period | Starts | Pass % | Fail daily % | Fail max % | Unfinished % | Median calendar days | Pass % with no edge |", "|---|---|---|---|---|---|---|---|---|---|"]
        for rules in cfg["prop"]["rule_sets"]:
            for rk in cfg["prop"]["risk_pct"]:
                for k in ("development", "holdout"):
                    q = challenge(d, rules, rk, *per[k]); e = d.loc[per[k][0]:per[k][1]]
                    z = challenge(e.assign(pnl=e["pnl"] - e["pnl"].mean()), rules, rk)
                    L.append(f"| {rules['name']} | {rk} | {k} | {q['starts']} | {q['pass']} | {q['daily']} | {q['max']} | {q['unfinished']} | {q['median_calendar_days']} | {z['pass']} |")
    out = (out_root or Path("results/ict")) / f"{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}-prop3-{hashlib.sha1(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:6]}"
    out.mkdir(parents=True)
    pd.concat([J[c].assign(candidate=c) for c in J]).to_csv(out / "journal_all.csv", index=False)
    pd.concat([D[c].assign(candidate=c) for c in D]).to_csv(out / "journal_days.csv")
    (out / "report.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return out


def run_frozen(cfg: dict):
    """Round 4: the frozen swing rule on index markets not used in rounds 1 to 3."""
    from pathlib import Path
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as ex:
        res = list(ex.map(_market, [(m, cfg) for m in cfg["data"]["symbols"]]))
    n = cfg["frozen"]["name"]
    L = [f"# Frozen swing rule on new markets\n\n{cfg['label']}\n", "| Market | Sessions | First | Last | Stats |", "|---|---|---|---|---|"]
    L += [f"| {s} | {i['sessions']} | {i['first']} | {i['last']} | {pm.st(o[n][0])} |" for s, o, i in res]
    s = pm.st(pd.concat([o[n][0] for _, o, _ in res]))
    L += ["", f"Pooled: {s}", f"Confirmed: {s['net'] > 0 and s['t'] >= cfg['confirm_t']}"]
    out = Path("results/ict/prop4-markets"); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return out


def run_portfolio(cfg: dict):
    """Round 6: qualify components on dev, combine them at equal risk, pick the risk on dev, read the test once."""
    from pathlib import Path
    from arbbot.twelvedata import fetch_prices
    per = cfg["periods"]
    cut = lambda q, k: q[(pd.to_datetime(q["date"]) >= per[k][0]) & (pd.to_datetime(q["date"]) <= per[k][1])]
    L, ctx = [f"# ROUND SIX portfolio\n\n{cfg['label']}\n", "| Market | First bar | Bars |", "|---|---|---|"], {}
    for m in cfg["markets"]:
        df = fetch_prices(m["symbol"], "1993-01-01", cfg["end"])
        df = df[pd.DatetimeIndex(df.index).weekday < 5].dropna(subset=["open", "high", "low", "close"])
        ctx[m["symbol"]] = daily_context(df, m["spread_frac"])
        L.append(f"| {m['symbol']} | {df.index[0]} | {len(df)} |")
    J, D = {}, {}
    for c in cfg["components"]:
        tr, mk = [], []
        for m in cfg["markets"]:
            if m["group"] == c["group"]:
                j = swing(ctx[m["symbol"]], c, {**cfg["costs"], **m["finance"]}).assign(market=m["symbol"], comp=c["name"])
                tr.append(j); mk.append(mark(j, ctx[m["symbol"]]))
        J[c["name"]], D[c["name"]] = pd.concat(tr), pd.concat(mk).groupby(level=0).sum()
    L += ["", "| Component | Dev stats | Qualifies |", "|---|---|---|"]
    use = []
    for c in cfg["components"]:
        s = pm.st(cut(J[c["name"]], "dev"))
        ok = c.get("confirmed") or (s.get("net", -9) > 0 and s.get("t", -9) >= cfg["min_t"])
        use += [c["name"]] if ok else []
        L.append(f"| {c['name']} | {s} | {bool(ok)} |")
    d, j = pd.concat([D[c] for c in use]).groupby(level=0).sum(), pd.concat([J[c] for c in use])
    base = [c["name"] for c in cfg["components"] if c.get("confirmed")]
    sharpe = lambda x, k: round(float((v := x["pnl"].reindex(pd.bdate_range(*per[k])).fillna(0)).mean() / v.std() * 252 ** 0.5), 2)
    L += ["", f"Portfolio: {use}", "", "| Component | Test stats (portfolio members only) |", "|---|---|"]
    L += [f"| {c} | {pm.st(cut(J[c], 'test'))} |" for c in use]
    for k in per:
        q = cut(j, k); wk = pd.to_datetime(q["fill_time"], utc=True).dt.strftime("%G-%V").nunique()
        weeks = (pd.Timestamp(per[k][1]) - max(pd.Timestamp(per[k][0]), pd.to_datetime(q["date"]).min())).days / 7
        L.append(f"\n{k}: {pm.st(q)}; Sharpe {sharpe(d, k)} (dip rule alone {sharpe(D[base[0]], k)}); weeks with a new trade {100 * wk / weeks:.0f}%")
    y = cut(j, "test").groupby(pd.to_datetime(cut(j, "test")["date"]).dt.year)["net_r"].agg(["count", "sum"])
    L += ["", "| Year | Trades | Total R |", "|---|---|---|"] + [f"| {a} | {int(b['count'])} | {b['sum']:.1f} |" for a, b in y.iterrows()]
    L += ["", "| Rules | Risk % | Chosen on dev | Period | Starts | Pass in 6m | Fail in 6m | Still running | Median days | No edge | Dip alone | Pass in 3m | Pass in 12m | Fail in 12m |", "|" + "---|" * 14]
    for rules in cfg["prop"]["rule_sets"]:
        dev = {rk: challenge(d, rules, rk, *per["dev"], horizon=183)["pass"] for rk in cfg["prop"]["risk_pct"]}
        pick = max(dev, key=dev.get)
        for rk in cfg["prop"]["risk_pct"]:
            for k in per:
                f = lambda x, h: challenge(x, rules, rk, *per[k], horizon=h)
                a, w, b = f(d, 183), d.loc[per[k][0]:per[k][1]], f(d, 365)
                z = f(w.assign(pnl=w["pnl"] - w["pnl"].mean()), 183)
                L.append(f"| {rules['name']} | {rk} | {'YES' if rk == pick else ''} | {k} | {a['starts']} | {a['pass']} | {round(a['daily'] + a['max'], 1)} | {a['unfinished']} | "
                         f"{a['median_calendar_days']} | {z['pass']} | {f(D[base[0]], 183)['pass']} | {f(d, 91)['pass']} | {b['pass']} | {round(b['daily'] + b['max'], 1)} |")
    out = Path(cfg["out"]); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L + ["", "ROUND SIX END"]) + "\n")
    return out
