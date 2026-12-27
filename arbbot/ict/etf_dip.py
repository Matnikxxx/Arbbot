"""Buy-only dip rule on US index and sector ETFs, daily bars, cash account (round 10). [Experimental]

Signal at the close: close above its 200-day average and RSI(2) under a threshold. Buy at the next open or with a one-day
limit order below the close. Sell at the next open after a close above the previous day's high (exit "high") or above the
5-day average (exit "ma5"), or after max_days closes; hard stop stop_atr x ATR(14) under the
entry, checked in every bar from the entry bar on, filled at the open when the bar opens below it.

This is a second implementation, written apart from prop_swing.swing: run() refuses to report if the two disagree on
any trade. account() then trades the signals in one cash account with a fixed number of equal slots, no
leverage and no interest on idle cash.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from arbbot.ict import prop_swing as ps


def indicators(df: pd.DataFrame) -> pd.DataFrame:
    c, h, l = df["close"], df["high"], df["low"]
    ch = c.diff()
    gain = ch.where(ch > 0, 0.0).ewm(alpha=0.5, adjust=False).mean()
    loss = (-ch).where(ch < 0, 0.0).ewm(alpha=0.5, adjust=False).mean()
    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    return df.assign(rsi=100 * gain / (gain + loss), atr=tr.rolling(14).mean(), up=c > c.rolling(200).mean(), high=c > h.shift(), ma5=c > c.rolling(5).mean())


def fill(q: dict, i: int, c: dict) -> float | None:
    """Next open, or a one-day limit order limit_atr x ATR under the signal close: filled only when price trades through it."""
    if not c.get("limit_atr"):
        return q["open"][i + 1]
    lim = q["close"][i] - c["limit_atr"] * q["atr"][i]
    return min(lim, q["open"][i + 1]) if q["low"][i + 1] < lim else None


def one(q: dict, i: int, c: dict, cost: float) -> dict | None:
    """Trade signalled at the close of bar i. None if there is no next bar or no fill."""
    a, n = i + 1, len(q["open"])
    if a >= n:
        return None
    entry = fill(q, i, c)
    if entry is None:
        return None
    risk = c["stop_atr"] * q["atr"][i]
    stop = entry - risk
    for j in range(a, n):
        if q["low"][j] <= stop:
            e, px, why = j, min(stop, q["open"][j]), "stop"
            break
        if (q[c["exit"]][j] or j - i >= c["max_days"]) and j + 1 < n:
            e, px, why = j + 1, q["open"][j + 1], "target" if q[c["exit"]][j] else "time"
            break
    else:
        e, px, why = n - 1, q["close"][n - 1], "open"
    paid = cost * entry * (2 if why == "stop" else 1)
    return {"i": i, "a": a, "e": e, "entry": entry, "exit": px, "reason": why, "ret": (px - entry - paid) / entry, "net_r": (px - entry - paid) / risk}


def arrays(df: pd.DataFrame) -> dict:
    d = indicators(df)
    return {k: d[k].to_numpy() for k in d}


def trades(q: dict, c: dict, cost: float) -> list[dict]:
    go = np.flatnonzero(q["up"] & (q["rsi"] < c["rsi"]) & np.isfinite(q["atr"]))
    out, free = [], -1
    for i in go:
        if i < free:
            continue
        t = one(q, i, c, cost)
        if t is None:
            continue
        out.append(t)
        free = t["e"] if t["reason"] == "stop" else t["e"] - 1   # the day of the exit decision may signal again
    return out


def account(data: dict, c: dict, cost: float, slots: int, start, end) -> tuple[pd.Series, pd.DataFrame]:
    """Daily closing equity (start 1.0) and the trades taken. More signals than free slots: lowest RSI first."""
    q = {s: arrays(d) for s, d in data.items()}
    at = {s: {t: i for i, t in enumerate(d.index)} for s, d in data.items()}
    days = sorted({t for d in data.values() for t in d.index if pd.Timestamp(start) <= t <= pd.Timestamp(end)})
    cash, held, buy, eq, last, log = 1.0, {}, [], [], 1.0, []

    def close_out(s, px, why, t):
        nonlocal cash
        p = held.pop(s)
        paid = cost * p["entry"] * (2 if why == "stop" else 1)
        cash += p["n"] * (px - paid)
        log.append({"market": s, "signal": p["signal"], "bought": p["day"], "sold": t, "reason": why, "ret": (px - paid) / p["entry"] - 1,
                    "net_r": (px - paid - p["entry"]) / p["risk"], "pnl": p["n"] * (px - paid - p["entry"]), "size": p["n"] * p["entry"]})

    for t in days:
        for s in [s for s, p in held.items() if p["sell"] and t in at[s]]:
            close_out(s, q[s]["open"][at[s][t]], held[s]["sell"], t)
        for s, i in buy[:slots - len(held)]:                   # one order per free slot; an unfilled limit order leaves it empty
            px = fill(q[s], i, c) if s not in held and t in at[s] and at[s][t] == i + 1 else None
            if px is not None:
                n = min(last / slots, cash) / px
                if n > 0:
                    cash -= n * px
                    risk = c["stop_atr"] * q[s]["atr"][i]
                    held[s] = {"n": n, "entry": px, "risk": risk, "stop": px - risk, "i": i, "day": t, "signal": data[s].index[i], "sell": None}
        buy = []
        for s in list(held):
            if t in at[s] and q[s]["low"][at[s][t]] <= held[s]["stop"]:
                close_out(s, min(held[s]["stop"], q[s]["open"][at[s][t]]), "stop", t)
        last = cash
        for s, p in held.items():
            i = at[s].get(t)
            p["mark"] = q[s]["close"][i] if i is not None else p.get("mark", p["entry"])
            last += p["n"] * p["mark"]
            if i is not None and (q[s][c["exit"]][i] or i - p["i"] >= c["max_days"]):
                p["sell"] = "target" if q[s][c["exit"]][i] else "time"
        eq.append(last)
        for s in data:
            i = at[s].get(t)
            if i is not None and q[s]["up"][i] and q[s]["rsi"][i] < c["rsi"] and np.isfinite(q[s]["atr"][i]) and (s not in held or held[s]["sell"]):
                buy.append((s, i))
        buy.sort(key=lambda b: q[b[0]]["rsi"][b[1]])
    open_now = [{"market": s, "bought": p["day"], "ret": p["mark"] / p["entry"] - 1, "sell_next_open": bool(p["sell"])} for s, p in held.items()]
    out = pd.DataFrame(log, columns=["market", "signal", "bought", "sold", "reason", "ret", "net_r", "pnl", "size"])
    out.attrs = {"open": open_now, "buy_next_open": [s for s, _ in buy]}
    return pd.Series(eq, index=pd.DatetimeIndex(days)), out


def perf(e: pd.Series) -> dict:
    r, y = e.pct_change().dropna(), (e.index[-1] - e.index[0]).days / 365.25
    return {"per_year_pct": round(100 * float ((e.iloc[-1] / e.iloc[0]) ** (1 / y) - 1), 1), "max_drawdown_pct": round(100 * float((e / e.cummax() - 1).min()), 1),
            "sharpe": round(float(r.mean() / r.std() * 252 ** 0.5), 2)}


def weeks(tr: pd.DataFrame, start, end, col="bought") -> float:
    return round(100 * tr[col].dt.strftime("%G-%V").nunique() / ((pd.Timestamp(end) - pd.Timestamp(start)).days / 7), 0)


def tstat(tr: pd.DataFrame) -> float:
    """On sums per signal week, because the ETFs fall and signal together."""
    w = tr.groupby(tr["signal"].dt.strftime("%G-%V"))["ret"].sum()
    return round(float(w.mean() / w.std() * len(w) ** 0.5), 2)


def summary(tr: pd.DataFrame) -> dict:
    w, l = tr["ret"][tr["ret"] > 0], tr["ret"][tr["ret"] <= 0]
    return {"trades": len(tr), "win_pct": round(100 * len(w) / len(tr), 1), "avg_trade_pct": round(100 * float(tr["ret"].mean()), 3), "avg_win_pct": round(100 * float(w.mean()), 2),
            "avg_loss_pct": round(100 * float(l.mean()), 2), "worst_pct": round(100 * float(tr["ret"].min()), 1), "t": tstat(tr)}


def cross_check(data: dict, c: dict, cost: float) -> int:
    """Both engines must give the same trades; returns how many were compared."""
    n = 0
    for s, d in data.items():
        a = pd.DataFrame([t for t in trades(arrays(d), c, cost) if t["i"] < len(d) - 2])
        b = ps.swing(ps.daily_context(d, cost), {"entry": c["swing_entry"], "side": "long", "stop_atr": c["stop_atr"], "max_days": c["max_days"]},
                     {"slip_mult": 1.0, "finance_long": 0.0, "finance_short": 0.0})
        b = b[b["a"] - 1 < len(d) - 2]
        # the exit cost basis differs (spread at the fill bar's close there, entry price here), so prices are compared, not net R
        if len(a) != len(b) or not (np.array_equal(a["a"], b["a"]) and np.array_equal(a["e"], b["e"]) and np.allclose(a["exit"], b["exit"])):
            raise AssertionError(f"{s}: the two engines disagree ({len(a)} and {len(b)} trades)")
        n += len(a)
    return n


def account_check(data: dict, c: dict, cost: float) -> int:
    """With a slot for every ETF the account must take exactly the trades of trades()."""
    _, tr = account(data, c, cost, len(data), "1900-01-01", "2100-01-01")
    n = 0
    for s, d in data.items():
        a = [t for t in trades(arrays(d), c, cost) if t["reason"] != "open"]
        b = tr[tr["market"] == s].sort_values("bought")
        if len(a) != len(b) or not np.allclose([t["ret"] for t in a], b["ret"]):
            raise AssertionError(f"{s}: trades and account disagree ({len(a)} and {len(b)})")
        n += len(a)
    return n


def run(cfg: dict):
    """Choose on dev, read the test once, then try to break the result."""
    from pathlib import Path
    from arbbot.twelvedata import fetch_prices
    data = {}
    for s in cfg["index"] + cfg["sector"]:
        d = fetch_prices(s, "1993-01-01", cfg["end"])[["open", "high", "low", "close"]].astype(float).dropna()
        bad = (d["high"] < d[["open", "close"]].max(axis=1) - 1e-6 * d["close"]) | (d["low"] > d[["open", "close"]].min(axis=1) + 1e-6 * d["close"])
        d.index = pd.DatetimeIndex(d.index).tz_localize(None).normalize()
        data[s] = d
        print("DATA", s, d.index[0].date(), d.index[-1].date(), len(d), "bad bars", int(bad.sum()), "largest day %", round(100 * d["close"].pct_change().abs().max(), 1))
    cost, per, L = cfg["cost"], cfg["periods"], [f"# ROUND TEN: {cfg.get('title', 'buy-only ETF dip rule')}\n\n{cfg['label']}\n"]
    ac = lambda c, p, k=cost, dd=data: account(dd, c, k, cfg["slots"], *p)
    L += ["| Variant | Trades checked in both engines | Dev summary | Weeks with a buy % |", "|---|---|---|---|"]
    ok = []
    for c in cfg["variants"]:
        n = cross_check(data, c, cost) if c.get("swing_entry") else account_check(data, c, cost); _, tr = ac(c, per["dev"]); s = summary(tr); w = weeks(tr, *per["dev"])
        L.append(f"| {c['name']} | {n} | {s} | {w} |")
        if s["t"] >= cfg["min_t"] and s["win_pct"] >= cfg["min_win"]:
            ok.append((w, c["name"]))
    pick = max(ok)[1] if ok else None
    L.append(f"\nChosen on dev: {pick}")
    if pick:
        c = next(v for v in cfg["variants"] if v["name"] == pick)
        L += ["", "| Period | Trades | Weeks with a buy % | Weeks with a position or trade % | Account | SPY buy and hold | Time in market % |", "|---|---|---|---|---|---|---|"]
        for k, p in per.items():
            e, tr = ac(c, p); spy = data["SPY"]["close"].loc[p[0]:p[1]]
            act = set()
            for a, b in zip(tr["bought"], tr["sold"]):
                act |= set(pd.date_range(a, b).strftime("%G-%V"))
            inv = tr["size"].mul((tr["sold"] - tr["bought"]).dt.days).sum() / (e.mean() * (e.index[-1] - e.index[0]).days)
            L.append(f"| {k} | {summary(tr)} | {weeks(tr, *p)} | {round(100 * len(act) / ((e.index[-1] - e.index[0]).days / 7))} | {perf(e)} | {perf(spy)} | {round(100 * inv)} |")
        p = per["test"]; e, tr = ac(c, p); s = summary(tr); r = summary(ac(c, per["recent"])[1])
        L.append(f"\nPassed the test: {s['t'] >= cfg['confirm_t'] and s['win_pct'] >= cfg['min_win'] and r['avg_trade_pct'] > 0}")
        full, ft = ac(c, per["all"])
        g = {k: ft[ft["market"].isin(cfg[k])] for k in ("index", "sector")}
        L += ["", f"Index ETFs, all years: {summary(g['index'])}", f"Sector ETFs (never used before), all years: {summary(g['sector'])}"]
        L += ["", "| ETF | Trades | Win % | Avg trade % |", "|---|---|---|---|"] + [f"| {m} | {len(x)} | {100 * (x['ret'] > 0).mean():.0f} | {100 * x['ret'].mean():.2f} |" for m, x in ft.groupby("market")]
        y = full.groupby(full.index.year).last().pct_change(); y.iloc[0] = full[full.index.year == y.index[0]].iloc[-1] / full.iloc[0] - 1
        sy = data["SPY"]["close"].loc[full.index[0]:]; sy = sy.groupby(sy.index.year).last().pct_change()
        L += ["", "| Year | Account % | SPY % | Trades sold | Win % |", "|---|---|---|---|---|"]
        for k, v in y.items():
            q = ft[ft["sold"].dt.year == k]
            L.append(f"| {k} | {100 * v:.1f} | {100 * sy.get(k, np.nan):.1f} | {len(q)} | {100 * (q['ret'] > 0).mean():.0f} |")
        m = full.groupby(full.index.to_period("M")).last().pct_change(); L += ["", "| Month | Account % | Trades sold | Wins |", "|---|---|---|---|"]
        for k, v in m[m.index >= cfg["months_from"]].items():
            q = ft[ft["sold"].dt.to_period("M") == k]; L.append(f"| {k} | {100 * v:.2f} | {len(q)} | {int((q['ret'] > 0).sum())} |")
        for nm, (a, b) in cfg["weeks"].items():
            z = full.loc[:a].iloc[-2] if pd.Timestamp(a) in full.index else full.loc[:a].iloc[-1]
            L += ["", f"{nm} ({a} to {b}): account {100 * (full.loc[:b].iloc[-1] / z - 1):.2f}%", "", "| ETF | Bought | Sold | Reason | Result % |", "|---|---|---|---|---|"]
            q = ft[(ft["sold"] >= a) & (ft["bought"] <= b)]
            L += [f"| {t.market} | {t.bought.date()} | {t.sold.date()} | {t.reason} | {100 * t.ret:.2f} |" for t in q.itertuples()]
        L += ["", f"Open at the end: {[{**o, 'bought': str(o['bought'].date()), 'ret': round(100 * float(o['ret']), 2)} for o in ft.attrs['open']]}", f"Buy at the next open: {ft.attrs['buy_next_open']}"]
        L += ["", "## Trying to break it (test period)", "", f"- As tested: {s}"]
        for t, k in (("twice", 2), ("five times", 5)):
            x, xt = ac(c, p, cost * k); L.append(f"- Costs {t} as high: {summary(xt)}, {perf(x)}")
        sh = []
        for d in data.values():
            q = arrays(d); q["rsi"], q["up"] = np.r_[np.nan, q["rsi"][:-1]], np.r_[False, q["up"][:-1]]
            sh += [t["ret"] for t in trades(q, c, cost) if pd.Timestamp(p[0]) <= d.index[t["i"]] <= pd.Timestamp(p[1])]
        L.append(f"- Every buy one day late: {len(sh)} trades, win {100 * np.mean(np.array(sh) > 0):.1f}%, average {100 * np.mean(sh):.3f}%")
        base, null, rng = [], [], np.random.default_rng(1)
        qs = {k: (arrays(d), (d.index >= p[0]) & (d.index <= p[1])) for k, d in data.items()}
        freq = {k: ((q["rsi"] < c["rsi"]) & q["up"] & w).sum() / max((q["up"] & w).sum(), 1) for k, (q, w) in qs.items()}
        for k, (q, w) in qs.items():
            base += [t["ret"] for t in trades({**q, "up": q["up"] & w}, c, cost)]
        for _ in range(200):
            z = []
            for k, (q, w) in qs.items():
                z += [t["ret"] for t in trades({**q, "up": q["up"] & w, "rsi": np.where(rng.random(len(w)) < freq[k], 0.0, 100.0)}, c, cost)]
            null.append((np.mean(z), np.mean(np.array(z) > 0)))
        null = np.array(null)
        L.append(f"- Random buy days in the same uptrends, same exits, 200 tries: average {100 * null[:, 0].mean():.3f}% a trade (best try {100 * null[:, 0].max():.3f}%), win {100 * null[:, 1].mean():.1f}%; "
                 f"the rule: {100 * np.mean(base):.3f}%, win {100 * np.mean(np.array(base) > 0):.1f}%")
        r = e.groupby(e.index.to_period("M")).last().pct_change().dropna().to_numpy()
        boot = np.sort([np.prod(1 + rng.choice(r, 12)) - 1 for _ in range(10000)])
        L.append(f"- Twelve months ahead, resampled test months: bad case (1 in 10) {100 * boot[1000]:.1f}%, middle {100 * boot[5000]:.1f}%, good case (1 in 10) {100 * boot[9000]:.1f}%, chance of a losing year {100 * (boot < 0).mean():.0f}%")
        L.append(f"- Months in profit in the test: {100 * (r > 0).mean():.0f}% (flat or no trades {100 * (r == 0).mean():.0f}%); worst month {100 * r.min():.1f}%")
        run_ = worst = 0
        for v in tr.sort_values("sold")["ret"]:
            run_ = run_ + 1 if v <= 0 else 0; worst = max(worst, run_)
        L.append(f"- Longest run of losing trades: {worst}")
    out = Path(cfg["out"]); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L + ["", "END OF ROUND"]) + "\n")
    return out


def _index_bars(m: dict, cfg: dict) -> dict:
    """Two daily panels from one-minute bars. "open": full session, filled one minute after the next open.
    "close": the session up to 10 minutes before its end, filled on the next minute; "open"[i + 1] then holds day i's fill."""
    from pathlib import Path
    from arbbot.ict import histdata
    from arbbot.ict.run import _years
    dc = {**cfg["data"], "end": m.get("end", cfg["data"]["end"])}
    d = histdata.load(m["symbol"], _years(dc), Path(dc["cache"]), 0, tuple(m["price_range"]))
    t = d.index.tz_convert(m["tz"])
    s0, s1 = m["session"]
    d = d.assign(day=t.tz_localize(None).normalize(), mm=t.hour * 60 + t.minute)
    d = d[(d["mm"] >= s0) & (d["mm"] < s1)]
    agg = dict(open=("open", "first"), high=("high", "max"), low=("low", "min"), close=("close", "last"), n=("open", "size"))
    a = d.groupby("day").agg(**agg)
    a = a[a["n"] >= 0.8 * (s1 - s0)]                          # half days and gaps are skipped
    a["open"] = d[d["mm"] > s0].groupby("day")["open"].first().reindex(a.index)
    b = d[d["mm"] < s1 - 10].groupby("day").agg(**agg).reindex(a.index)
    late = d[d["mm"] >= s1 - 10].groupby("day")["open"].first().reindex(a.index)
    b["open"] = late.shift()
    keep = b["open"].notna()
    return {"open": a[["open", "high", "low", "close"]], "close": b.loc[keep, ["open", "high", "low", "close"]]}


def _index_trades(m: dict, d: pd.DataFrame, c: dict, timing: str, cfg: dict, q: dict | None = None) -> pd.DataFrame:
    rows, days = [], d.index
    lag = 1 if timing == "close" else 0                       # the fill in row a happened on the day before it
    for t in trades(q or arrays(d), c, 0.0):
        if t["reason"] == "open":
            continue
        b, s = days[t["a"] - lag], days[t["e"] - lag]
        gross = t["exit"] / t["entry"] - 1
        fee = m["assumed_spread"] * (1 + cfg["slip"]) / t["entry"]
        swap = (s - b).days / 365 * cfg["finance_long"]
        rows.append({"market": m["symbol"], "signal": days[t["i"]], "bought": b, "sold": s, "entry": t["entry"], "exit": t["exit"], "gross": gross, "ret": gross - fee - swap})
    return pd.DataFrame(rows, columns=["market", "signal", "bought", "sold", "entry", "exit", "gross", "ret"])


def _index_equity(tr: pd.DataFrame, panels: dict, size: float) -> pd.Series:
    """Compounded daily account; each position is `size` x the account, marked at session closes, costs booked at the exit."""
    days = sorted(set().union(*[set(p.index) for p in panels.values()]))
    r = pd.Series(0.0, index=pd.DatetimeIndex(days))
    for t in tr.itertuples():
        c = panels[t.market]["close"].loc[t.bought:t.sold]
        px = np.r_[t.entry, c.to_numpy()[:-1], t.exit]        # closes from the buying day to the day before the sale, then the exit
        step = np.diff(px) / t.entry
        step[-1] += t.ret - t.gross
        r.loc[c.index] += size * step
    return (1 + r).cumprod()


def index_run(cfg: dict):
    from pathlib import Path
    c, per, M = cfg["rule"], cfg["periods"], cfg["markets"]
    bars = {m["symbol"]: _index_bars(m, cfg) for m in M}
    cut = lambda t, k: t[(t["signal"] >= per[k][0]) & (t["signal"] <= per[k][1])]
    T = {(m["symbol"], w): _index_trades(m, bars[m["symbol"]][w], c, w, cfg) for m in M for w in ("open", "close")}
    L = [f"# INDEX DIP\n\n{cfg['label']}\n", "| Market | Timing | Dev summary |", "|---|---|---|"]
    L += [f"| {s} | {w} | {summary(cut(t, 'dev'))} |" for (s, w), t in T.items()]
    core = [m["symbol"] for m in M if m.get("core")]
    pooled = {w: summary(cut(pd.concat([T[s, w] for s in core]), "dev")) for w in ("open", "close")}
    w = max(pooled, key=lambda k: pooled[k]["t"])
    use = core + [m["symbol"] for m in M if not m.get("core") and (z := summary(cut(T[m["symbol"], w], "dev")))["t"] >= cfg["min_t"] and z["avg_trade_pct"] > 0]
    L += ["", f"Core pooled on dev: {pooled}", f"Chosen on dev: timing {w}, markets {use}", "", "| Set | Period | Summary | Before costs, average % | Weeks with a buy % | Account, 100% a position | Account, 50% a position |", "|---|---|---|---|---|---|---|"]
    panel = {s: bars[s]["open"] for s in use}
    for nm, S in (("chosen", use), *((s, [s]) for s in use)):
        tr = pd.concat([T[s, w] for s in S])
        for k, p in per.items():
            q = cut(tr, k)
            e = [perf(_index_equity(q, {s: panel[s].loc[p[0]:p[1]] for s in S}, z)) for z in (1.0, 0.5)]
            L.append(f"| {nm} | {k} | {summary(q)} | {100 * q['gross'].mean():.3f} | {weeks(q, *p)} | {e[0]} | {e[1]} |")
    tr = pd.concat([T[s, w] for s in use]).sort_values("sold")
    s, r = summary(cut(tr, "test")), summary(cut(tr, "y2026"))
    L += ["", f"Passed the test: {s['t'] >= cfg['confirm_t'] and s['win_pct'] >= 60 and s['avg_trade_pct'] > 0}. Ahead in 2026: {r['avg_trade_pct'] > 0}"]
    e = _index_equity(tr, panel, 1.0)
    for f, nm in (("Y", "Year"), ("M", "Month")):
        g = e.groupby(e.index.to_period(f)).last(); g = g / g.shift().fillna(1) - 1
        L += ["", f"| {nm} | Account %, 100% a position | Trades sold | Wins |", "|---|---|---|---|"]
        for k, v in g[g.index >= ("2011" if f == "Y" else "2026-01")].items():
            q = tr[tr["sold"].dt.to_period(f) == k]; L.append(f"| {k} | {100 * v:.2f} | {len(q)} | {int((q['ret'] > 0).sum())} |")
    p = per["test"]; rng = np.random.default_rng(1); null = []
    qs = {}
    for m in M:
        if m["symbol"] in use:
            d = bars[m["symbol"]][w]; q = arrays(d); on = q["up"] & (d.index >= p[0]) & (d.index <= p[1])
            qs[m["symbol"]] = (m, d, q, on, (on & (q["rsi"] < c["rsi"])).sum() / on.sum())
    for _ in range(200):
        z = pd.concat([_index_trades(m, d, c, w, cfg, {**q, "up": on, "rsi": np.where(rng.random(len(on)) < f, 0.0, 100.0)}) for m, d, q, on, f in qs.values()])
        null.append(z["ret"].mean())
    L += ["", f"Random buy days in the same uptrends, 200 tries: average {100 * np.mean(null):.3f}% a trade, best {100 * np.max(null):.3f}%; the rule {s['avg_trade_pct']}%"]
    wm = e.loc[p[0]:p[1]]; wm = wm.groupby(wm.index.to_period("M")).last().pct_change().dropna().to_numpy()
    boot = np.sort([np.prod(1 + rng.choice(wm, 12)) - 1 for _ in range(10000)])
    L.append(f"Twelve months ahead (100% a position), resampled test months: 1 in 10 below {100 * boot[1000]:.1f}%, middle {100 * boot[5000]:.1f}%, 1 in 10 above {100 * boot[9000]:.1f}%, losing year {100 * (boot < 0).mean():.0f}%")
    L.append(f"Data end: {({s: str(bars[s]['open'].index[-1].date()) for s in use})}")
    out = Path(cfg["out"]); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return out


def index_recent(cfg: dict):
    """The frozen close-timing rule on SPY and QQQ five-minute bars this year, standing in for US500 and US100 (HistData lags)."""
    from pathlib import Path
    from arbbot.twelvedata import fetch_prices
    from arbbot.ict.multi import signal_arrays
    c, z, T, P = {"rsi": 1, "stop_atr": 1000.0, **cfg["rule"]}, cfg["recent"], [], {}
    calc = (lambda x: signal_arrays(x, c["model"])) if "model" in c else arrays
    L = ["# INDEX DIP RECENT", "", cfg["label"], ""]
    for sym, etf, frac in z["proxies"]:
        day = fetch_prices(etf, "2024-06-01", z["end"], adjust="splits")[["open", "high", "low", "close"]].astype(float)
        day.index = pd.DatetimeIndex(day.index).tz_localize(None).normalize()
        parts = [fetch_prices(etf, a, b, interval="5min", adjust="splits", timezone="America/New_York") for a, b in z["chunks"]]
        d = pd.concat(parts)[["open", "high", "low", "close"]].astype(float).sort_index()
        d = d[~d.index.duplicated()]
        t = pd.DatetimeIndex(d.index)
        d = d.assign(day=t.tz_localize(None).normalize(), mm=t.hour * 60 + t.minute)
        n = d.groupby("day").size()
        b = d[d["mm"] < 950].groupby("day").agg(high=("high", "max"), low=("low", "min"), close=("close", "last"))
        late = d[d["mm"] == 950].groupby("day")["open"].first()
        short = sorted(set(n.index[n < 70]) | (set(b.index) - set(late.index)))
        b = b.drop(index=[s for s in short if s in b.index])      # half days: no 15:50 price
        x = pd.concat([day.loc[day.index < b.index[0]], b.assign(open=np.nan)[["open", "high", "low", "close"]]])
        x["open"] = late.reindex(x.index).fillna(x["close"]).shift()
        x = x.iloc[1:]
        m = {"symbol": sym, "assumed_spread": frac * float(x["close"].iloc[-1])}
        q = calc(x)
        T.append(_index_trades(m, x, c, "close", cfg, q)); P[sym] = x
        L += [f"{sym} on {etf}: five-minute days {b.index[0].date()} to {b.index[-1].date()}, {len(b)} used, skipped {[str(s.date()) for s in short]}; last close {q['close'][-1]:.2f}, 200-day average {np.mean(q['close'][-200:]):.2f}, buy signal now {bool(q['up'][-1] and q['rsi'][-1] < c['rsi'])}, above 5-day average {bool(q['ma5'][-1])}"]
        L += [f"{sym} open trade: {[(str(x.index[t['i']].date()), round(100 * t['ret'], 2)) for t in trades(q, c, 0.0) if t['reason'] == 'open']}"]
    tr = pd.concat(T); tr = tr[tr["bought"] >= z["start"]].sort_values("bought")
    e = _index_equity(tr, {s: x.loc[z["start"]:] for s, x in P.items()}, 1.0)
    L += ["", f"All of it: {summary(tr)}; account {100 * (e.iloc[-1] - 1):.2f}% at 100% a position", "", "| Month | Account % | Trades sold | Wins |", "|---|---|---|---|"]
    g = e.groupby(e.index.to_period("M")).last(); g = g / g.shift().fillna(1) - 1
    for k, v in g.items():
        q = tr[tr["sold"].dt.to_period("M") == k]; L.append(f"| {k} | {100 * v:.2f} | {len(q)} | {int((q['ret'] > 0).sum())} |")
    for nm, (a, b) in z["weeks"].items():
        L.append(f"{nm} ({a} to {b}): account {100 * (e.loc[:b].iloc[-1] / e.loc[:pd.Timestamp(a) - pd.Timedelta(days=1)].iloc[-1] - 1):.2f}%")
    L += ["", "| Index | Bought | Sold | Result % |", "|---|---|---|---|"] + [f"| {t.market} | {t.bought.date()} | {t.sold.date()} | {100 * t.ret:.2f} |" for t in tr.itertuples()]
    for s in tr["market"].unique():
        L.append(f"{s}: {summary(tr[tr['market'] == s])}")
    out = Path(cfg["out"] + "-recent"); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L + ["", "END OF ROUND"]) + "\n")
    return out
