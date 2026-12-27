"""Round 13: several short-term ideas on US100, US500 and forex one-minute bars, combined if they qualify. [Experimental]

Daily ideas decide 10 minutes before the cash close on the session so far and fill on the next minute (buy-only):
  weak_close   above the 200-day average, close in the bottom 20% of the day's range; out above yesterday's high
  down3        above the average, three lower closes in a row; out above the 5-day average
  monday       above the average, a down Monday; out at the first higher close
  month_turn   last-but-one weekday of the month, no trend filter; out after four closes
Gap ideas use one-minute fills with the stop checked before the target:
  open_gap     above the average, the cash open is gap x ATR(14) under yesterday's close; buy at 09:31, target that
               close, out at 15:50, stop one ATR
  weekend_gap  fade the move from Friday's last price to Sunday 18:30 New York when it exceeds gap x the 14-day mean
               range; target Friday's price, stop stop_x gaps away, out Monday 16:30
Costs: spread plus half a spread of slippage, commission on forex, financing per night. Sunday forex spreads are taken
as twice the FXCM weekday median for that half hour (assumed).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from arbbot.ict import etf_dip as ed, prop_fast as pf

COLS = ["market", "signal", "bought", "sold", "entry", "exit", "gross", "ret"]


def signal_arrays(d: pd.DataFrame, model: str) -> dict:
    q = ed.arrays(d)
    cl, h, l = d["close"], d["high"], d["low"]
    lower = lambda n: q["up"] & (cl.diff() < 0).rolling(n).sum().eq(n).to_numpy()
    if model == "month_turn":
        one = np.timedelta64(1, "M")
        sig = np.array([np.busday_count(t, t.astype("datetime64[M]") + one) == 2 for t in d.index.to_numpy().astype("datetime64[D]")])
    else:
        sig = {"weak_close": q["up"] & ((cl - l) < 0.2 * (h - l)).to_numpy(), "down3": lower(3), "down2": lower(2),
               "monday": q["up"] & (cl.diff() < 0).to_numpy() & (d.index.weekday == 0)}[model]
    return {**q, "up": sig, "rsi": np.zeros(len(d)), "higher": (cl.diff() > 0).to_numpy(), "never": np.zeros(len(d), bool)}


def daily(m, panel, c, cfg):
    d = panel["close"]
    return ed._index_trades(m, d, {"rsi": 1, "stop_atr": 1000.0, **c}, "close", cfg, signal_arrays(d, c["model"]))


def etf_history(cfg: dict):
    """The frozen rule on US index ETF daily bars before the one-minute data: filled at the next open, and at the signal close."""
    from pathlib import Path
    from arbbot.twelvedata import fetch_prices
    c, z, T = {"rsi": 1, "stop_atr": 1000.0, **cfg["rule"]}, cfg["etf"], {"next open": [], "signal close": []}
    L = ["# DOWN DAYS HISTORY", "", cfg["label"], "", "| ETF | Fill | Summary |", "|---|---|---|"]
    for s in z["symbols"]:
        d = fetch_prices(s, "1993-01-01", z["end"])[["open", "high", "low", "close"]].astype(float)
        d.index = pd.DatetimeIndex(d.index).tz_localize(None).normalize()
        m = {"symbol": s, "assumed_spread": 0.0004 * float(d["close"].median())}
        for w, x, lag in (("next open", d, "open"), ("signal close", d.assign(open=d["close"].shift()).iloc[1:], "close")):
            t = ed._index_trades(m, x, c, lag, cfg, signal_arrays(x, c["model"])); T[w].append(t)
            L.append(f"| {s} | {w} | {ed.summary(t)} |")
    for w, t in T.items():
        a = pd.concat(t); u = ed.summary(a)
        L += ["", f"All, {w}: {u}; before costs {100 * a['gross'].mean():.3f}%. Confirmed: {u['t'] >= 1.65 and u['win_pct'] >= 60}"]
    out = Path(cfg["out"] + "-history"); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L + ["", "END OF ROUND"]) + "\n")
    return out


def _trade(m, x, side, a, stop, tgt, end, signal, cfg):
    e, px, why = pf._exit(x, side, a, end, stop, tgt)
    en, sp = x["o"][a], x["spread"]
    gross = side * (px - en) / en
    fee = ((sp[a] + sp[e]) / 2 * (1 + cfg["slip"]) + (sp[e] if why == "stop" else 0)) / en
    swap = (x["night"][e] - x["night"][a]) / 365 * (cfg["finance_long"] if side == 1 and m["group"] == "index" else 0.02)
    day = lambda i: pd.Timestamp(x["date"][i])
    return {"market": m["symbol"], "signal": signal, "bought": day(a), "sold": day(e), "entry": en, "exit": px, "gross": gross, "ret": gross - fee - swap}


def open_gap(m, panel, c, cfg, x):
    d = panel["open"]                                         # full sessions: yesterday's values are final before the open
    q, rows = ed.arrays(d), []
    first = {pd.Timestamp(x["date"][a]): (a, b) for a, b in pf.ps.pm.day_slices(x)}
    for i in range(1, len(d)):
        if not q["up"][i - 1] or not np.isfinite(q["atr"][i - 1]) or d.index[i] not in first:
            continue
        a, b = first[d.index[i]]
        a1, e1 = a + np.searchsorted(x["min"][a:b], 571), a + np.searchsorted(x["min"][a:b], 950)
        if e1 >= b or x["min"][a1] > 575:
            continue
        pc, atr, op = q["close"][i - 1], q["atr"][i - 1], x["o"][a1]
        if x["c"][a1 - 1] < pc - c["gap"] * atr and op < pc:
            rows.append(_trade(m, x, 1, a1, op - atr, pc, e1, d.index[i], cfg))
    return pd.DataFrame(rows, columns=COLS)


def weekend_gap(m, panel, c, cfg, x):
    cut = np.flatnonzero(np.diff(x["night"])) + 1
    seg = [(p, q) for p, q in zip(np.r_[0, cut], np.r_[cut, len(x["o"])]) if q - p > 600]
    rng = pd.Series([x["h"][p:q].max() - x["l"][p:q].min() for p, q in seg]).rolling(14).mean().to_numpy()
    rows = []
    for k in range(14, len(seg) - 1):
        (p0, q0), (p, q) = seg[k], seg[k + 1]
        if x["ny"][q0 - 1].weekday() != 4 or x["night"][p] - x["night"][p0] != 3:
            continue
        a = p + np.searchsorted(x["mm"][p:q], 90)             # 18:30
        end = p + np.searchsorted(x["mm"][p:q], 1410)         # Monday 16:30
        if a >= q or end >= q or x["mm"][a] > 100 or a == p:
            continue
        fri, now = x["c"][q0 - 1], x["c"][a - 1]
        gap = now - fri
        side = -1 if gap > 0 else 1
        if abs(gap) > c["gap"] * rng[k] and side * (fri - x["o"][a]) > 0:
            rows.append(_trade(m, x, side, a, x["o"][a] - side * c["stop_x"] * abs(gap), fri, end, pd.Timestamp(x["date"][a]), cfg))
    return pd.DataFrame(rows, columns=COLS)


def _market(args):
    m, cfg = args
    import json
    from pathlib import Path
    from arbbot.ict import histdata
    from arbbot.ict.run import _years
    df = histdata.load(m["symbol"], _years({**cfg["data"], "end": m.get("end", cfg["data"]["end"])}), Path(cfg["data"]["cache"]), m.get("assumed_spread", 0), tuple(m["price_range"]))
    x = pf.light(df, tuple(m["session"]), m.get("tz", "America/New_York"))
    panel = ed._index_bars({"tz": "America/New_York", **m}, cfg) if m["group"] != "fx" else None
    if m["group"] == "fx":
        s = np.array(json.loads(Path(cfg["fx_spreads"]).read_text())[m["symbol"]])[x["min"] // 30]
        sunday = x["ny"].weekday == 6
        x["spread"] = s * np.where(sunday, 2, 1) + m["commission"] * x["c"]
    out = {}
    for c in cfg["components"]:
        if m["group"] in c["groups"]:
            out[c["name"]] = globals()[c["model"]](m, panel, c, cfg, x) if c["model"] in ("open_gap", "weekend_gap", "day_dip") else daily(m, panel, c, cfg)
    return m["symbol"], out, panel["open"] if panel else None


def run(cfg: dict):
    from concurrent.futures import ProcessPoolExecutor
    from pathlib import Path
    per = cfg["periods"]
    cut = lambda t, k: t[(t["signal"] >= per[k][0]) & (t["signal"] <= per[k][1])]
    with ProcessPoolExecutor(3) as ex:
        res = list(ex.map(_market, [(m, cfg) for m in cfg["markets"]]))
    group = {m["symbol"]: m["group"] for m in cfg["markets"]}
    L = [f"# ROUND 13\n\n{cfg['label']}\n", "| Component | Group | Dev summary | Before costs, average % | Weeks with a trade % | Markets ahead |", "|---|---|---|---|---|---|"]
    use = {}
    for c in cfg["components"]:
        for g in c["groups"]:
            t = pd.concat([o[c["name"]] for s, o, _ in res if group[s] == g])
            q = cut(t, "dev")
            if len(q) < 30:
                L.append(f"| {c['name']} | {g} | {len(q)} trades: too few | | | |"); continue
            s, up = ed.summary(q), q.groupby("market")["ret"].sum() > 0
            L.append(f"| {c['name']} | {g} | {s} | {100 * q['gross'].mean():.3f} | {ed.weeks(q, *per['dev'])} | {up.sum()}/{len(up)} |")
            fam = (c["model"], g)
            if s["t"] >= cfg["min_t"] and s["win_pct"] >= cfg["min_win"] and s["avg_trade_pct"] > 0 and up.mean() > 0.5 and s["t"] > use.get(fam, (0,))[0]:
                use[fam] = (s["t"], c["name"], t)
    L += ["", f"Qualified on dev: {[(v[1], k[1]) for k, v in use.items()]}"]
    if use:
        L += ["", "| Component | Period | Summary | Weeks with a trade % |", "|---|---|---|---|"]
        sets = {f"{v[1]} {k[1]}": v[2] for k, v in use.items()}
        for n, t in {**sets, "ALL": pd.concat(sets.values())}.items():
            L += [f"| {n} | {k} | {ed.summary(q) if len(q := cut(t, k)) > 2 else len(q)} | {ed.weeks(q, *p)} |" for k, p in per.items()]
        a = pd.concat(sets.values(), ignore_index=True)
        for f, nm, z in (("Y", "Year", "2011"), ("M", "Month", "2026-01")):
            g = a[a["sold"] >= z].groupby(a["sold"].dt.to_period(f))["ret"].agg(["count", "sum", lambda v: (v > 0).mean()])
            L += ["", f"| {nm} | Trades | Sum of trade results % | Win % |", "|---|---|---|---|"] + [f"| {k} | {int(r.iloc[0])} | {100 * r.iloc[1]:.2f} | {100 * r.iloc[2]:.0f} |" for k, r in g.iterrows()]
    out = Path(cfg["out"]); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return out


def dip_arrays(d: pd.DataFrame, c: dict) -> dict:
    """Buy when at least `need` of the listed dip signs hold at the close; `trend` asks for a close above the 200-day average."""
    q = ed.arrays(d)
    cl, h, l = d["close"], d["high"], d["low"]
    s = {"down1": cl.diff() < 0, "half": (cl - l) < 0.5 * (h - l), "down2": (cl.diff() < 0).rolling(2).sum().eq(2), "down3": (cl.diff() < 0).rolling(3).sum().eq(3),
         "weak": (cl - l) < 0.2 * (h - l), "rsi10": pd.Series(q["rsi"] < 10, d.index), "low5": cl <= cl.rolling(5).min(),
         "monday": (cl.diff() < 0) & (d.index.weekday == 0)}
    on = sum(s[k].to_numpy().astype(int) for k in c["signs"]) >= c["need"]
    on = on & (q["up"] if c["trend"] else np.arange(len(d)) >= 200)
    return {**q, "up": on, "rsi": np.zeros(len(d)), "higher": (cl.diff() > 0).to_numpy()}


def dips_run(cfg: dict):
    """US index ETFs, daily bars from their start. Bought and sold at the signal close (the 15:50 index version is checked
    separately on one-minute bars) and, as a harder check, at the next open."""
    from pathlib import Path
    from arbbot.twelvedata import fetch_prices
    per, D = cfg["periods"], {}
    for s in cfg["symbols"]:
        d = fetch_prices(s, "1993-01-01", cfg["end"])[["open", "high", "low", "close"]].astype(float)
        d.index = pd.DatetimeIndex(d.index).tz_localize(None).normalize()
        D[s] = d
    cut = lambda t, k: t[(t["signal"] >= per[k][0]) & (t["signal"] <= per[k][1])]

    def make(v, S, fill="close", q=None):
        c, T = {"rsi": 1, "stop_atr": 1000.0, "max_days": 10, **v}, []
        for s in S:
            d = D[s]
            x = d if fill == "open" else d.assign(open=d["close"].shift()).iloc[1:]
            T.append(ed._index_trades({"symbol": s, "assumed_spread": 0.0}, x, c, fill, cfg, q(s, x) if q else dip_arrays(x, c)))
        t = pd.concat(T, ignore_index=True)
        return t.assign(ret=t["ret"] - cfg["cost"])
    L = [f"# MORE DIPS\n\n{cfg['label']}\n", "| Rule | Markets | Dev summary | Weeks with a buy % |", "|---|---|---|---|"]
    best = None
    for v in cfg["variants"]:
        for n, S in cfg["sets"].items():
            q = cut(make(v, S), "dev"); s, w = ed.summary(q), ed.weeks(q, *per["dev"])
            L.append(f"| {v['name']} | {n} | {s} | {w} |")
            if s["t"] >= cfg["min_t"] and s["win_pct"] >= 60 and s["avg_trade_pct"] > 0 and (best is None or w > best[0]):
                best = (w, v, n)
    out = Path(cfg["out"]); out.mkdir(parents=True, exist_ok=True)
    if best:
        _, v, n = best; S = cfg["sets"][n]; tr = make(v, S); size = 1 / len(S)
        L += ["", f"Chosen on dev: {v} on {S}", "", "| Set | Fill | Period | Summary | Weeks with a buy % |", "|---|---|---|---|---|"]
        for nm, SS in ((n, S), *((s, [s]) for s in S)):
            for f in ("close", "open"):
                t = make(v, SS, f)
                L += [f"| {nm} | {f} | {k} | {ed.summary(q) if len(q := cut(t, k)) > 2 else len(q)} | {ed.weeks(q, *p)} |" for k, p in per.items()]
        won, r = ed.summary(cut(tr, "test")), ed.summary(cut(tr, "y2026"))
        L += ["", f"Passed the test: {won['t'] >= 1.65 and won['win_pct'] >= 60 and won['avg_trade_pct'] > 0}. Ahead in 2026: {r['avg_trade_pct'] > 0}"]
        e = ed._index_equity(tr, {s: D[s] for s in S}, size)
        hold = (1 + pd.concat([D[s]["close"].pct_change() for s in S], axis=1).reindex(e.index).fillna(0).mean(axis=1)).cumprod()
        L += ["", "| Period | Account, equal slice each | Holding them all in equal parts |", "|---|---|---|"]
        L += [f"| {k} | {ed.perf(e.loc[p[0]:p[1]] / e.loc[p[0]:p[1]].iloc[0])} | {ed.perf(hold.loc[p[0]:p[1]] / hold.loc[p[0]:p[1]].iloc[0])} |" for k, p in per.items()]
        for f, nm, z in (("Y", "Year", "1994"), ("M", "Month", "2026-01"), ("W-SUN", "Week", "2026-12-07")):
            g = e.groupby(e.index.to_period(f)).last(); g = g / g.shift().fillna(1) - 1
            L += ["", f"| {nm} | Account % | Trades sold | Wins |", "|---|---|---|---|"]
            for k, x in g[g.index >= pd.Period(z, f)].items():
                q = tr[tr["sold"].dt.to_period(f) == k]; L.append(f"| {k} | {100 * x:.2f} | {len(q)} | {int((q['ret'] > 0).sum())} |")
        rng, null = np.random.default_rng(1), []
        c = {"rsi": 1, "stop_atr": 1000.0, "max_days": 10, **v}
        base, a = {}, per["test"][0]
        for s in S:
            x = D[s].assign(open=D[s]["close"].shift()).iloc[1:]; q = ed.arrays(x)
            pool = (q["up"] if v["trend"] else np.ones(len(x), bool)) & (x.index >= a)
            base[s] = (q, pool, dip_arrays(x, c)["up"][x.index >= a].sum() / pool.sum(), (x["close"].diff() > 0).to_numpy())
        for _ in range(200):
            f = lambda s, x: {**base[s][0], "up": base[s][1] & (rng.random(len(x)) < base[s][2]), "rsi": np.zeros(len(x)), "higher": base[s][3]}
            z = make(v, S, "close", f); null.append((z["ret"].mean(), (z["ret"] > 0).mean()))
        L += ["", f"Random buy days (same trend filter, exits and rate), 200 tries: average {100 * np.mean([x[0] for x in null]):.3f}% a trade, best {100 * np.max([x[0] for x in null]):.3f}%, wins {100 * np.mean([x[1] for x in null]):.0f}%; the rule {won['avg_trade_pct']}%"]
        w = e.loc[a:]; w = w.groupby(w.index.to_period("M")).last().pct_change().dropna().to_numpy()
        b = np.sort([np.prod(1 + rng.choice(w, 12)) - 1 for _ in range(10000)])
        L.append(f"Twelve months ahead, resampled test months: 1 in 10 below {100 * b[1000]:.1f}%, middle {100 * b[5000]:.1f}%, 1 in 10 above {100 * b[9000]:.1f}%, losing year {100 * (b < 0).mean():.0f}%")
        for s in S:
            x = D[s].assign(open=D[s]["close"].shift()).iloc[1:]; q = dip_arrays(x, c)
            L.append(f"{s}: last bar {x.index[-1].date()}, buy sign on it {bool(q['up'][-1])}, open {[(str(x.index[t['i']].date()), round(100 * t['ret'], 2)) for t in ed.trades(q, c, 0.0) if t['reason'] == 'open']}")
        L += ["", "| ETF | Bought | Sold | Result % |", "|---|---|---|---|"] + [f"| {t.market} | {t.bought.date()} | {t.sold.date()} | {100 * t.ret:.2f} |" for t in tr[tr["sold"] >= "2026-11-15"].sort_values("sold").itertuples()]
    (out / "report.md").write_text("\n".join(L + ["", "END OF ROUND"]) + "\n")
    return out


def _spot(args):
    """Every dip rule on one gold or forex market, bought and sold short, decided at 15:50 New York and filled on the next minute."""
    import json
    from pathlib import Path
    from arbbot.ict import histdata
    from arbbot.ict.run import _years
    m, cfg = args
    df = histdata.load(m["symbol"], _years(cfg["data"]), Path(cfg["data"]["cache"]), 0, tuple(m["price_range"]))
    # shifting by 8h10m makes each 15:50-to-15:50 day one calendar date; Sunday evening falls in Monday
    day = (df.index.tz_convert("America/New_York").tz_localize(None) + pd.Timedelta(hours=8, minutes=10)).normalize()
    b = df.groupby(day).agg(open=("open", "first"), high=("high", "max"), low=("low", "min"), close=("close", "last"), n=("open", "size"))
    fill = b["open"].reindex(b.index + pd.Timedelta(days=1)).to_numpy()      # first price after the decision
    b = b.assign(fill=fill)
    b = b[(b["n"] >= 1000) & (b.index.weekday < 5) & b["fill"].notna()]
    spread = m["assumed_spread"] if "assumed_spread" in m else json.loads(Path(cfg["fx_spreads"]).read_text())[m["symbol"]][31]
    cost = spread * (1 + cfg["slip"]) / float(b["close"].median()) + m.get("commission", 0)
    out = {}
    for side in ("buy", "sell"):
        d = b[["open", "high", "low", "close", "fill"]]
        if side == "sell":                                    # a short is a buy of the upside-down price
            d = (1 / d).rename(columns={"high": "low", "low": "high"})
        d = d.assign(open=d["fill"].shift()).iloc[1:][["open", "high", "low", "close"]]
        for v in cfg["variants"]:
            c = {"rsi": 1, "stop_atr": 1000.0, "max_days": 10, **v}
            t = ed._index_trades({"symbol": f"{m['symbol']} {side}", "assumed_spread": 0.0}, d, c, "close", cfg, dip_arrays(d, c))
            out[v["name"], side] = t.assign(ret=t["ret"] - cost)
    return m["symbol"], out


def _etf(args):
    """Every dip rule on one index ETF from daily bars, bought and mirrored short, filled at the signal close."""
    from arbbot.twelvedata import fetch_prices
    m, cfg = args
    d0 = fetch_prices(m["symbol"], "1993-01-01", cfg["end"])[["open", "high", "low", "close"]].astype(float)
    d0.index = pd.DatetimeIndex(d0.index).tz_localize(None).normalize()
    out = {}
    for side in ("buy", "sell"):
        d = d0 if side == "buy" else (1 / d0).rename(columns={"high": "low", "low": "high"})
        for fill, lag in (("", "close"), (" next open", "open")):
            x = d[["open", "high", "low", "close"]] if fill else d.assign(open=d["close"].shift()).iloc[1:][["open", "high", "low", "close"]]
            for v in cfg["variants"]:
                c = {"rsi": 1, "stop_atr": 1000.0, "max_days": 10, **v}
                t = ed._index_trades({"symbol": f"{m['symbol']} {side}", "assumed_spread": 0.0}, x, c, lag, cfg, dip_arrays(x, c))
                out[v["name"] + fill, side] = t.assign(ret=t["ret"] - cfg["cost"])
    return m["symbol"], out


def spot_run(cfg: dict):
    from concurrent.futures import ProcessPoolExecutor
    from pathlib import Path
    per = cfg["periods"]
    cut = lambda t, k: t[(t["signal"] >= per[k][0]) & (t["signal"] <= per[k][1])]
    jobs = [(m, cfg) for m in cfg["markets"]]
    if cfg["data"].get("source") == "twelvedata":
        res = dict(map(_etf, jobs))
    else:
        with ProcessPoolExecutor(3) as ex:
            res = dict(ex.map(_spot, jobs))
    L = [f"# SPOT DIPS\n\n{cfg['label']}\n", "| Rule | Set | Dev summary | Before costs, average % | Weeks with a trade % | Markets ahead |", "|---|---|---|---|---|---|"]
    best = {}
    for name, (S, sides) in cfg["sets"].items():
        for v in cfg["variants"]:
            t = pd.concat([res[s][v["name"], k] for s in S for k in sides], ignore_index=True)
            q = cut(t, "dev"); s, w = ed.summary(q), ed.weeks(q, *per["dev"]); up = q.groupby("market")["ret"].sum() > 0
            L.append(f"| {v['name']} | {name} | {s} | {100 * q['gross'].mean():.3f} | {w} | {up.sum()}/{len(up)} |")
            if s["t"] >= cfg["min_t"] and s["win_pct"] >= cfg.get("min_win", 60) and w >= cfg.get("min_weeks", 0) and s["avg_trade_pct"] > 0 and up.mean() > 0.5 and w > best.get(name, (0,))[0]:
                best[name] = (w, v["name"], t)
    L += ["", f"Qualified on dev: {[(k, b[1]) for k, b in best.items()]}"]
    for k, (_, n, t) in best.items():
        L += ["", f"## {k}: {n}", ""] + [f"- {p}: {ed.summary(cut(t, p))}, weeks {ed.weeks(cut(t, p), *per[p])}%" for p in per]
        S, sides = cfg["sets"][k]
        if (n + " next open", sides[0]) in res[S[0]]:
            u = pd.concat([res[x][n + " next open", y] for x in S for y in sides], ignore_index=True)
            L += [f"- filled at the next open, {p}: {ed.summary(cut(u, p))}" for p in per]
        for f, z in (("Y", "2000"), ("M", "2025-01"), ("W", "2026-11-30")):
            g = t.groupby(t["sold"].dt.to_period(f))["ret"].agg(["count", "sum"]); L.append(f"- {({str(i): (int(r['count']), round(100 * r['sum'], 2)) for i, r in g[g.index >= pd.Period(z, f)].iterrows()})}")
    out = Path(cfg["out"]); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L + ["", "END OF ROUND"]) + "\n")
    print("\n".join(L))
    return out


def day_dip(m, panel, c, cfg, x):
    """Same-day dip: uptrend (yesterday above its 200-day average), first minute from 10:00 to 14:00 whose close is `drop` x ATR(14)
    under the 09:30 open. Buy the next minute; sell at 15:50, or earlier on a return to the open if `target`. No stop."""
    d = panel["open"]                                         # full sessions: yesterday's values are final before the open
    q, rows = ed.arrays(d), []
    first = {pd.Timestamp(x["date"][a]): (a, b) for a, b in pf.ps.pm.day_slices(x)}
    for i in range(1, len(d)):
        if not q["up"][i - 1] or not np.isfinite(q["atr"][i - 1]) or d.index[i] not in first:
            continue
        a, b = first[d.index[i]]
        at = lambda t: a + np.searchsorted(x["min"][a:b], t)
        o0, a1, a2, e1 = at(570), at(600), at(840), at(950)
        if e1 >= b or x["min"][o0] > 575:
            continue
        op = x["o"][o0]
        hit = np.flatnonzero(x["c"][a1:a2] <= op - c["drop"] * q["atr"][i - 1])
        if len(hit) and x["o"][a1 + hit[0] + 1] < op:
            rows.append(_trade(m, x, 1, a1 + hit[0] + 1, 0.0, op if c["target"] else np.inf, e1, d.index[i], cfg))
    return pd.DataFrame(rows, columns=COLS)


def account_report(cfg: dict):
    """One frozen dip rule as an account, for both fills: years, months, weeks, drawdown, higher costs and random buy days."""
    from pathlib import Path
    from arbbot.twelvedata import fetch_prices
    c, per, S, D = {"rsi": 1, "stop_atr": 1000.0, "max_days": 10, **cfg["rule"]}, cfg["periods"], cfg["symbols"], {}
    for s in S:
        d = fetch_prices(s, "1993-01-01", cfg["end"])[["open", "high", "low", "close"]].astype(float)
        d.index = pd.DatetimeIndex(d.index).tz_localize(None).normalize()
        D[s] = d
    L = [f"# ACCOUNT\n\n{cfg['label']}\n"]
    for fill in ("open", "close"):
        X = {s: d if fill == "open" else d.assign(open=d["close"].shift()).iloc[1:] for s, d in D.items()}
        Q = {s: dip_arrays(x, c) for s, x in X.items()}
        mk = lambda q, cost=cfg["cost"]: pd.concat([ed._index_trades({"symbol": s, "assumed_spread": 0.0}, X[s], c, fill, cfg, q[s]) for s in S], ignore_index=True).pipe(lambda t: t.assign(ret=t["ret"] - cost))
        t = mk(Q); e = {z: ed._index_equity(t, D, z) for z in (0.5, 1.0)}
        cut = lambda t, k: t[(t["signal"] >= per[k][0]) & (t["signal"] <= per[k][1])]
        L += ["", f"## Filled at the {'next open' if fill == 'open' else 'signal close'}", "", "| Period | Trades | Weeks with a buy % | Account, half in each | Account, full in each |", "|---|---|---|---|---|"]
        for k, (a, b) in per.items():
            L.append(f"| {k} | {ed.summary(cut(t, k))} | {ed.weeks(cut(t, k), a, b)} | {ed.perf(e[0.5].loc[a:b] / e[0.5].loc[:a].iloc[-1])} | {ed.perf(e[1.0].loc[a:b] / e[1.0].loc[:a].iloc[-1])} |")
        L += [f"- {s} from 2019: {ed.summary(q)}" for s in S if len(q := cut(t[t["market"] == s], "test"))]
        L += [f"- costs x{k} from 2019: {ed.summary(cut(mk(Q, k * cfg['cost']), 'test'))}" for k in (2, 3, 5)]
        rng, null = np.random.default_rng(1), []
        for _ in range(200):
            z = cut(mk({s: {**Q[s], "up": rng.random(len(X[s])) < Q[s]["up"].mean()} for s in S}), "test")
            null.append((z["ret"].mean(), (z["ret"] > 0).mean()))
        L.append(f"- random buy days from 2019, same exits: average {100 * np.mean([n[0] for n in null]):.3f}% a trade, best of 200 {100 * max(n[0] for n in null):.3f}%, wins {100 * np.mean([n[1] for n in null]):.0f}%")
        for f, z in (("Y", "2000"), ("M", "2025-01"), ("W-SUN", "2026-11-30")):
            r = pd.DataFrame({k: (g := v.groupby(v.index.to_period(f)).last()) / g.shift().fillna(1) - 1 for k, v in e.items()})
            L += ["", f"| {f[0]} | Half in each % | Full in each % | Trades sold | Win % |", "|---|---|---|---|---|"]
            for i, v in r[r.index >= pd.Period(z, f)].iterrows():
                q = t[t["sold"].dt.to_period(f) == i]; L.append(f"| {i} | {100 * v[0.5]:.2f} | {100 * v[1.0]:.2f} | {len(q)} | {100 * (q['ret'] > 0).mean():.0f} |")
        L += ["", "| Market | Bought | Sold | Result % |", "|---|---|---|---|"] + [f"| {x.market} | {x.bought.date()} | {x.sold.date()} | {100 * x.ret:.2f} |" for x in t[t["sold"] >= "2026-12-01"].sort_values("sold").itertuples()]
        for s in S:
            o = [(str(X[s].index[x["i"]].date()), round(100 * x["ret"], 2)) for x in ed.trades(Q[s], c, 0.0) if x["reason"] == "open"]
            L.append(f"\n{s}: last bar {X[s].index[-1].date()}, buy sign {bool(Q[s]['up'][-1])}, open trades {o}")
    out = Path(cfg["out"]); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L + ["", "END OF ROUND"]) + "\n")
    return out
