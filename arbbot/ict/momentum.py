"""Momentum rules that trade often, on one-minute US100, gold and forex bars. [Experimental]

Every decision uses bars that have closed; the fill is the open of the next one-minute bar. Costs per round trip: the spread
plus `slip` of it, commission on forex, and overnight financing for the trend rule.
  noise   band around the day's open: open (or yesterday's close, whichever is further) +/- `band` x the 14-day mean absolute
          move from the open at that minute. Checked every 30 minutes; in the direction of a break; out when price is back
          inside the band or crosses the day's average price; flat at the end of the session.
  orb     direction of the first n minutes, stop at the other end of that range, flat at the end of the session.
  last30  the sign of yesterday's close to today's first 30 minutes, held over the last 30 minutes.
  trend   daily breakout of the highest or lowest close of `n` days, out at the opposite `out`-day extreme.
The band and opening-range ideas follow published work on US index ETFs, recalled from memory and not checked here.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from arbbot.ict import etf_dip as ed

COLS = ["market", "signal", "bought", "sold", "side", "entry", "exit", "gross", "ret"]


def panel(df: pd.DataFrame, s0: int, s1: int) -> dict:
    """Day x minute arrays for one New York session; days with under 95% of their minutes are dropped."""
    t = df.index.tz_convert("America/New_York")
    mm, day = t.hour * 60 + t.minute, t.tz_localize(None).normalize()
    k = np.asarray((mm >= s0) & (mm < s1) & (t.weekday < 5))
    days, row = np.unique(day[k].to_numpy(), return_inverse=True)
    col = np.asarray(mm)[k] - s0
    out = {}
    for n in ("open", "high", "low", "close"):
        a = np.full((len(days), s1 - s0), np.nan)
        a[row, col] = df[n].to_numpy()[k]
        out[n] = a
    ok = (np.isfinite(out["close"]).mean(axis=1) >= 0.95) & np.isfinite(out["open"][:, 0]) & np.isfinite(out["open"][:, -1])
    out = {n: a[ok] for n, a in out.items()}
    c = pd.DataFrame(out["close"]).ffill(axis=1).to_numpy()   # a missing minute keeps the last price
    out["open"] = np.where(np.isfinite(out["open"]), out["open"], np.c_[out["open"][:, 0], c[:, :-1]])
    out["high"], out["low"] = (np.where(np.isfinite(out[n]), out[n], c) for n in ("high", "low"))
    return {**out, "close": c, "days": pd.DatetimeIndex(days[ok])}


def _rows(m, p, L, fin=0.0):
    r = pd.DataFrame(L, columns=["d0", "d1", "side", "entry", "exit"])
    d = p["days"]
    b, s = d[r["d0"].astype(int)], d[r["d1"].astype(int)]
    gross = r["side"] * (r["exit"] / r["entry"] - 1)
    cost = m["cost_abs"] / r["entry"] + m["cost_frac"] + (s - b).days / 365 * fin
    return pd.DataFrame({"market": m["symbol"], "signal": b, "bought": b, "sold": s, "side": r["side"], "entry": r["entry"], "exit": r["exit"], "gross": gross, "ret": gross - cost})[COLS]


def noise(m, p, c):
    O, C = p["open"], p["close"]
    n = O.shape[1]
    move = np.abs(C / O[:, :1] - 1)
    sig = pd.DataFrame(move).rolling(14).mean().shift().to_numpy() * c["band"]
    avg = np.cumsum((p["high"] + p["low"] + C) / 3, axis=1) / np.arange(1, n + 1)
    L = []
    for d in range(15, len(O)):
        hi, lo = max(O[d, 0], C[d - 1, -1]), min(O[d, 0], C[d - 1, -1])
        pos = 0
        for j in range(29, n - 30, 30):
            x, up, dn = C[d, j], hi * (1 + sig[d, j]), lo * (1 - sig[d, j])
            new = pos
            if pos == 1 and x < max(up, avg[d, j]) or pos == -1 and x > min(dn, avg[d, j]):
                new = 0
            if new == 0:
                new = 1 if x > up else -1 if x < dn and c["short"] else 0
                if new and pos == new:
                    new = 0                                   # stopped by the average price: stay out until the next check
            if new != pos:
                f = O[d, j + 1]
                if pos:
                    L.append((d, d, pos, en, f))
                pos, en = new, f
        if pos:
            L.append((d, d, pos, en, O[d, -1]))
    return _rows(m, p, L)


def orb(m, p, c):
    O, H, Lo, C = p["open"], p["high"], p["low"], p["close"]
    n, L = c["n"], []
    for d in range(1, len(O)):
        s = np.sign(C[d, n - 1] - O[d, 0])
        if s == 0 or (s < 0 and not c["short"]):
            continue
        en, stop = O[d, n], Lo[d, :n].min() if s > 0 else H[d, :n].max()
        if s * (en - stop) <= 0:
            continue
        hit = np.flatnonzero((Lo[d, n:-1] <= stop) if s > 0 else (H[d, n:-1] >= stop))
        ex = O[d, -1] if not len(hit) else (min if s > 0 else max)(stop, O[d, n + hit[0]])
        L.append((d, d, s, en, ex))
    return _rows(m, p, L)


def last30(m, p, c):
    O, C = p["open"], p["close"]
    s = np.r_[0, np.sign(C[1:, 29] / C[:-1, -1] - 1)]
    return _rows(m, p, [(d, d, s[d], O[d, -30], O[d, -1]) for d in range(1, len(O)) if s[d]])


def trend(m, p, c):
    """Decided on the price two minutes before the session ends, filled at the last minute's open."""
    x = pd.Series(p["close"][:, -2]); f = p["open"][:, -1]
    hi, lo = x.shift().rolling(c["n"]).max(), x.shift().rolling(c["n"]).min()
    oh, ol = x.shift().rolling(c["out"]).max(), x.shift().rolling(c["out"]).min()
    pos, L = 0, []
    for d in range(c["n"] + 1, len(x)):
        new = pos
        if pos == 1 and x[d] < ol[d] or pos == -1 and x[d] > oh[d]:
            new = 0
        if new == 0:
            new = 1 if x[d] > hi[d] else -1 if x[d] < lo[d] and c["short"] else 0
        if new != pos:
            if pos:
                L.append((d0, d, pos, f[d0], f[d]))
            pos, d0 = new, d
    return _rows(m, p, L, m["finance"])


def _market(args):
    import json
    from pathlib import Path
    from arbbot.ict import histdata
    from arbbot.ict.run import _years
    m, cfg = args
    df = histdata.load(m["symbol"], _years(cfg["data"]), Path(cfg["data"]["cache"]), 0, tuple(m["price_range"]))
    p = panel(df, *m["session"])
    sp = m["assumed_spread"] if "assumed_spread" in m else float(np.mean(json.loads(Path(cfg["fx_spreads"]).read_text())[m["symbol"]][m["session"][0] // 30:m["session"][1] // 30]))
    m = {**m, "cost_abs": sp * (1 + cfg["slip"]), "cost_frac": m.get("commission", 0)}
    return m["symbol"], {c["name"]: globals()[c["model"]](m, p, c) for c in cfg["components"]}


def run(cfg: dict):
    from concurrent.futures import ProcessPoolExecutor
    from pathlib import Path
    per = cfg["periods"]
    cut = lambda t, k: t[(t["signal"] >= per[k][0]) & (t["signal"] <= per[k][1])]
    with ProcessPoolExecutor(3) as ex:
        res = dict(ex.map(_market, [(m, cfg) for m in cfg["markets"]]))
    if "dev_cost" in cfg:                                     # today's relative cost on the old, much lower prices
        for o in res.values():
            for t in o.values():
                k = t["signal"] <= per["dev"][1]
                t.loc[k, "ret"] = t.loc[k, "gross"] - cfg["dev_cost"] - (t.loc[k, "sold"] - t.loc[k, "bought"]).dt.days / 365 * cfg.get("dev_fin", 0)
    L = [f"# MOMENTUM\n\n{cfg['label']}\n", "| Rule | Set | Dev summary | Before costs, average % | Weeks with a trade % | Markets ahead |", "|---|---|---|---|---|---|"]
    ok = []
    for g, S in cfg["sets"].items():
        for c in cfg["components"]:
            t = pd.concat([res[s][c["name"]] for s in S], ignore_index=True); q = cut(t, "dev"); s = ed.summary(q)
            up = q.groupby("market")["ret"].sum() > 0
            L.append(f"| {c['name']} | {g} | {s} | {100 * q['gross'].mean():.3f} | {ed.weeks(q, *per['dev'])} | {up.sum()}/{len(up)} |")
            if s["t"] >= cfg["min_t"] and s["win_pct"] >= cfg.get("min_win", 0) and s["avg_trade_pct"] > 0 and up.mean() > 0.5:
                ok.append((g, c["name"], t))
    L += ["", f"Qualified on dev: {[o[:2] for o in ok]}"]
    for g, n, t in ok:
        L += ["", f"## {g}: {n}", ""] + [f"- {k}: {ed.summary(cut(t, k))}, weeks {ed.weeks(cut(t, k), *per[k])}%, sum {100 * cut(t, k)['ret'].sum():.1f}%, before costs {100 * cut(t, k)['gross'].sum():.1f}%" for k in per]
        for f, z in (("Y", "2011"), ("M", "2026-01")):
            a = t.groupby(t["sold"].dt.to_period(f))["ret"].agg(["count", "sum"]); L.append(f"- {({str(i): (int(r['count']), round(100 * r['sum'], 1)) for i, r in a[a.index >= z].iterrows()})}")
    out = Path(cfg["out"]); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L + ["", "END OF ROUND"]) + "\n")
    print("\n".join(L))
    return out


def _down3(m, bars, mode):
    """The saved dip rules on US100: card 25 (three lower closes, 15:50) or card 26 (three signs, next open)."""
    from arbbot.ict import multi
    c = {"rsi": 1, "stop_atr": 1000.0, "max_days": 10, "exit": "ma5"}
    cfg = {"slip": 0.5, "finance_long": 0.06}
    if mode == "card25":
        return ed._index_trades(m, bars["close"], c, "close", cfg, multi.signal_arrays(bars["close"], "down3"))
    c |= {"signs": ["down3", "weak", "monday"], "need": 1, "trend": True}
    return ed._index_trades(m, bars["open"], c, "open", cfg, multi.dip_arrays(bars["open"], c))


def daily_returns(noise_t, dip_t, bars, z=(1.0, 1.0)):
    """Account return per day: the intraday rule plus the dip rule marked to market, `z` times the account in each."""
    days = bars["open"].index
    e = ed._index_equity(dip_t, {dip_t["market"].iloc[0]: bars["open"]}, z[1])
    r = e.pct_change().fillna(e.iloc[0] - 1)
    n = noise_t.groupby("sold")["ret"].sum() * z[0]
    return r.reindex(r.index.union(n.index)).fillna(0).add(n, fill_value=0)


def combo(cfg: dict):
    from pathlib import Path
    from arbbot.ict import histdata
    from arbbot.ict.run import _years
    m, per = cfg["market"], cfg["periods"]
    df = histdata.load(m["symbol"], _years(cfg["data"]), Path(cfg["data"]["cache"]), 0, tuple(m["price_range"]))
    p = panel(df, 570, 960)
    n = noise({**m, "cost_abs": m["assumed_spread"] * 1.5, "cost_frac": 0}, p, {"band": 1.0, "short": True})
    k = n["signal"] <= per["dev"][1]
    n.loc[k, "ret"] = n.loc[k, "gross"] - cfg["dev_cost"]
    bars = ed._index_bars({"tz": "America/New_York", **m}, cfg)
    dip = {c: _down3(m, bars, c) for c in ("card25", "card26")}
    R = {c: daily_returns(n, d, bars) for c, d in dip.items()}
    wk = lambda r: r.groupby(r.index.to_period("W")).sum()
    t = lambda r: float(wk(r).mean() / wk(r).std() * len(wk(r)) ** 0.5)
    dev = {c: t(r.loc[per["dev"][0]:per["dev"][1]]) for c, r in R.items()}
    best = max(dev, key=dev.get)
    L = [f"# MOMENTUM PLUS DIPS\n\n{cfg['label']}\n", f"Dev t of the pair: {dev}; chosen {best}", "", "| Part | Period | t | Account, 100% in each | Account, 50% in each | Weeks with a trade % |", "|---|---|---|---|---|---|"]
    zero = dip[best].iloc[:0]
    d50 = daily_returns(n, dip[best], bars, (0.5, 0.5))
    all_t = pd.concat([n[["signal", "bought", "sold", "ret"]], dip[best][["signal", "bought", "sold", "ret"]]])
    seen = set(p["days"].to_period("W"))
    for k, (a, b) in per.items():
        r, h = R[best].loc[a:b], d50.loc[a:b]
        q = all_t[(all_t["bought"] >= a) & (all_t["bought"] <= b)]
        w = {x for x in seen if pd.Timestamp(a) <= x.start_time and x.end_time <= pd.Timestamp(b) + pd.Timedelta(days=7)}
        L.append(f"| both | {k} | {t(r):.2f} | {ed.perf((1 + r).cumprod())} | {ed.perf((1 + h).cumprod())} | {100 * len(w & set(q['bought'].dt.to_period('W'))) / len(w):.0f} |")
    x = pd.concat([n.groupby("sold")["ret"].sum().rename("n"), daily_returns(n.iloc[:0], dip[best], bars).rename("d")], axis=1).fillna(0)
    L.append(f"\nCorrelation of weekly results between the two parts: {wk(x['n']).corr(wk(x['d'])):.2f}")
    for f, z in (("Y", "2011"), ("M", "2026-01")):
        g = pd.DataFrame({"100": R[best], "50": d50}).groupby(R[best].index.to_period(f)).apply(lambda v: (1 + v).prod() - 1)
        L += ["", "| Period | 100% in each | 50% in each |", "|---|---|---|"] + [f"| {i} | {100 * v['100']:.1f} | {100 * v['50']:.1f} |" for i, v in g[g.index >= z].iterrows()]
    w = R[best].loc[per["test"][0]:per["test"][1]]; w = w.groupby(w.index.to_period("M")).sum().to_numpy(); rng = np.random.default_rng(1)
    b = np.sort([np.prod(1 + rng.choice(w, 12)) - 1 for _ in range(10000)])
    L.append(f"\nTwelve months ahead at 100% in each: 1 in 10 below {100 * b[1000]:.1f}%, middle {100 * b[5000]:.1f}%, 1 in 10 above {100 * b[9000]:.1f}%, losing year {100 * (b < 0).mean():.0f}%, a year of 10% or more {100 * (b >= .1).mean():.0f}%")
    out = Path(cfg["out"]); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L + ["", "END OF ROUND"]) + "\n")
    print("\n".join(L))
    return out


def vendor(cfg: dict):
    """The frozen noise rule on Twelve Data one-minute ETF bars (QQQ for US100, DIA for US30)."""
    from pathlib import Path
    from arbbot.twelvedata import TwelveDataError, fetch_prices
    L = [f"# MOMENTUM ON ETF MINUTES\n\n{cfg['label']}\n"]
    for m in cfg["markets"]:
        parts = []
        for a, b in m["ranges"]:
            for s in pd.date_range(a, b, freq="14D"):         # at most 11 sessions, so one page of 5,000 bars
                e = min(s + pd.Timedelta(days=14), pd.Timestamp(b))
                if s >= e:
                    continue
                try:
                    parts.append(fetch_prices(m["symbol"], str(s.date()), str(e.date()), interval="1min", adjust="splits", timezone="America/New_York"))
                except TwelveDataError as err:
                    # the vendor answers 400 before its one-minute history starts; after that an error is an error
                    if parts or not any(k in str(err).lower() for k in ("no data", "400")):
                        raise
                    L.append(f"{m['symbol']} {s.date()}: no data")
        d = pd.concat(parts).sort_index(); d = d[~d.index.duplicated()]
        d.index = pd.DatetimeIndex(d.index).tz_localize("America/New_York").tz_convert("UTC")
        p = panel(d, 570, 960)
        t = noise({"symbol": m["symbol"], "cost_abs": 0.0, "cost_frac": cfg["cost"]}, p, {"band": 1.0, "short": True})
        L += ["", f"## {m['symbol']}: {len(p['days'])} full days, {p['days'][0].date()} to {p['days'][-1].date()}", "", f"All: {ed.summary(t)}, before costs {100 * t['gross'].mean():.3f}% a trade"]
        for f, z in (("Y", "2011"), ("M", "2026-01"), ("W", "2026-11-09")):
            g = t.groupby(t["sold"].dt.to_period(f))["ret"].agg(["count", "sum", lambda v: (v > 0).sum()])
            L += ["", f"| {f} | Trades | Sum % | Wins |", "|---|---|---|---|"] + [f"| {i} | {int(r.iloc[0])} | {100 * r.iloc[1]:.2f} | {int(r.iloc[2])} |" for i, r in g[g.index >= pd.Period(z, f)].iterrows()]
        weeks = set(p["days"].to_period("W")); L.append(f"\nWeeks with a trade: {len(weeks & set(t['bought'].dt.to_period('W')))} of {len(weeks)}")
    out = Path(cfg["out"]); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L + ["", "END OF ROUND"]) + "\n")
    return out


def first_break(m, p, c):
    """One trade a day: the first noise-band break seen at a 30-minute check. `side`: both, long, or trend (long above the
    200-day average, short below, on yesterday's close). Out at the session's end, or earlier at `target` / `stop` times the
    14-day mean session range; the stop is checked first inside a minute, and a target needs a trade through it."""
    O, H, Lo, C = p["open"], p["high"], p["low"], p["close"]
    n = O.shape[1]
    sig = pd.DataFrame(np.abs(C / O[:, :1] - 1)).rolling(14).mean().shift().to_numpy()
    rng = pd.Series(H.max(1) - Lo.min(1)).rolling(14).mean().shift().to_numpy()
    last = pd.Series(C[:, -1]); up = (last > last.rolling(200).mean()).shift(fill_value=False).to_numpy()
    L = []
    for d in range(200, len(O)):
        hi, lo = max(O[d, 0], C[d - 1, -1]), min(O[d, 0], C[d - 1, -1])
        for j in range(29, n - 30, 30):
            s = 1 if C[d, j] > hi * (1 + sig[d, j]) else -1 if C[d, j] < lo * (1 - sig[d, j]) else 0
            if c["side"] == "long" and s < 0 or c["side"] == "trend" and s and s != (1 if up[d] else -1):
                s = 0
            if not s:
                continue
            a, en, ex = j + 1, O[d, j + 1], O[d, -1]
            if c.get("target"):
                t, k = en + s * c["target"] * rng[d], en - s * c["stop"] * rng[d]
                bad = np.flatnonzero((Lo[d, a:-1] <= k) if s > 0 else (H[d, a:-1] >= k))
                good = np.flatnonzero((H[d, a:-1] > t) if s > 0 else (Lo[d, a:-1] < t))
                b, g = (bad[0] if len(bad) else n), (good[0] if len(good) else n)
                if b < n and b <= g:
                    ex = (min if s > 0 else max)(k, O[d, a + b])
                elif g < n:
                    ex = t
            L.append((d, d, s, en, ex))
            break
    return _rows(m, p, L)


def overnight(m, p, c):
    """Buy at the last minute of the session, sell one minute after the next open (`exit` open) or at the last minute of the
    next session (`exit` close). `when`: any day, a down day, or a price in the bottom half or 30% of the day's range, on
    prices two minutes before the fill. `up` asks for a price above the 200-day average."""
    O, C, d = p["open"], p["close"], p["days"]
    x = pd.Series(C[:, -3])
    hi, lo = p["high"][:, :-2].max(1), p["low"][:, :-2].min(1)
    pos = (x.to_numpy() - lo) / np.maximum(hi - lo, 1e-9)
    on = {"any": np.ones(len(x), bool), "down": (x < pd.Series(C[:, -1]).shift()).to_numpy(), "half": pos < 0.5, "low30": pos < 0.3}[c["when"]]
    if c["up"]:
        on = on & (x > pd.Series(C[:, -1]).rolling(200).mean().shift()).to_numpy()
    j = 1 if c["exit"] == "open" else -1
    L = [(i, i + 1, 1, O[i, -1], O[i + 1, j]) for i in range(200, len(O) - 1) if on[i] and (d[i + 1] - d[i]).days <= 5]
    return _rows(m, p, L, m["finance"])
