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
                t.loc[k, "ret"] = t.loc[k, "gross"] - cfg["dev_cost"]
    L = [f"# MOMENTUM\n\n{cfg['label']}\n", "| Rule | Set | Dev summary | Before costs, average % | Weeks with a trade % | Markets ahead |", "|---|---|---|---|---|---|"]
    ok = []
    for g, S in cfg["sets"].items():
        for c in cfg["components"]:
            t = pd.concat([res[s][c["name"]] for s in S], ignore_index=True); q = cut(t, "dev"); s = ed.summary(q)
            up = q.groupby("market")["ret"].sum() > 0
            L.append(f"| {c['name']} | {g} | {s} | {100 * q['gross'].mean():.3f} | {ed.weeks(q, *per['dev'])} | {up.sum()}/{len(up)} |")
            if s["t"] >= cfg["min_t"] and s["avg_trade_pct"] > 0 and up.mean() > 0.5:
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
