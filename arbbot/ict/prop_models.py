"""Transcript models for prop-firm challenges, pre-registered 2026-12-26 (configs/ict/prop_search.json). [Experimental]

ifvg: "mech model" / "Forever model". A long needs, in this order: a sweep of a known low (previous day, Asia,
      London or last confirmed 15-minute swing low), a close back above it, then a close above every bearish FVG of
      the highest timeframe (5 to 1 minutes) present in the down leg (inversion). Stop at the leg low.
box:  15-minute candle wicks through the last confirmed 15-minute swing low and closes back above it; enter when a
      1-minute bar of the next 15 minutes closes above that close. Stop at the candle low.
orb:  non-ICT baseline: first 1-minute close outside the opening range; stop on the other side.

Timing: every signal uses closed bars only. Entry is the OPEN of the next 1-minute bar, at market. The stop is checked
before the target in every bar, the entry bar included. Shorts are longs on mirrored prices. Costs: one spread per
round trip plus slip_mult spreads on stops.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from arbbot.ict import detect, histdata, prop

MIN = 60_000_000_000


def context(df: pd.DataFrame, tz: str = "America/New_York", session: tuple = (570, 960)) -> dict:
    """Arrays shared by all candidates. 15-minute values are indexed by the 1-minute bar from which they are known.
    tz and session (minutes of day) are the cash session of the market; the ICT models assume the New York default."""
    ny = df.index.tz_convert(tz)
    m15 = df.resample("15min", label="left", closed="left").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()
    known = m15.index + pd.Timedelta(minutes=15)          # a 15-minute bar is known at its close
    hh, ll = m15["high"].to_numpy(), m15["low"].to_numpy()
    n = len(m15)
    sh, sl = np.full(n, np.nan), np.full(n, np.nan)       # last 2-bar swing confirmed by bar i
    for i in range(4, n):
        p = i - 2
        sh[i] = hh[p] if hh[p] > max(hh[p - 2], hh[p - 1], hh[p + 1], hh[p + 2]) else sh[i - 1]
        sl[i] = ll[p] if ll[p] < min(ll[p - 2], ll[p - 1], ll[p + 1], ll[p + 2]) else sl[i - 1]
    ema = m15["close"].ewm(span=200, adjust=False, min_periods=200).mean().to_numpy()
    trend = np.sign(m15["close"].to_numpy() - ema)
    at = known.searchsorted(df.index, side="right") - 1   # last 15-minute bar closed at or before this bar's open
    take = lambda x: np.where(at >= 0, x[np.maximum(at, 0)], np.nan)
    return {"ny": ny, "min": detect.minutes_of_day(ny), "date": np.array(ny.date), "t": df.index.as_unit("ns").asi8,
            "o": df["open"].to_numpy(), "h": df["high"].to_numpy(), "l": df["low"].to_numpy(), "c": df["close"].to_numpy(),
            "spread": df["spread"].to_numpy(), "sh": take(sh), "sl": take(sl), "trend": np.nan_to_num(take(trend)), "session": session}


def mirror(x: dict) -> dict:
    return {**x, "o": -x["o"], "h": -x["l"], "l": -x["h"], "c": -x["c"], "sh": -x["sl"], "sl": -x["sh"], "trend": -x["trend"]}


def day_slices(x: dict) -> list:
    d = x["date"]
    cut = np.flatnonzero(d[1:] != d[:-1]) + 1
    return list(zip(np.r_[0, cut], np.r_[cut, len(d)]))


def _bars(x, a, b, tf):
    """Clock-aligned tf-minute bars fully inside [a, b): (close index, high, low, close)."""
    if b <= a:                                            # no bars before the window end (early close, data gap)
        return np.array([], int), np.array([]), np.array([]), np.array([])
    k = x["t"][a:b] // (tf * MIN)
    e = np.flatnonzero(np.r_[k[1:] != k[:-1], True])
    s = np.r_[0, e[:-1] + 1]
    done = x["t"][a + e] % (tf * MIN) == (tf - 1) * MIN   # drop a bar that has not closed yet
    h = np.maximum.reduceat(x["h"][a:b], s); l = np.minimum.reduceat(x["l"][a:b], s)
    return (a + e)[done], h[done], l[done], x["c"][a + e][done]


def ifvg_long(x, a, b, prev, c, levels, other=None):
    """First long signal of the day: (signal bar, stop) or None. `levels`: fixed lows known before the window."""
    m, l, cl = x["min"], x["l"], x["c"]
    w0, w1 = a + np.searchsorted(m[a:b], detect.hm(c["window"][0])), a + np.searchsorted(m[a:b], detect.hm(c["window"][1]))
    s0 = max(a, w0 - 60)
    for t in range(w0, w1):
        if c["trend"] and x["trend"][t] != 1:
            continue
        lo = max(s0, t - c["max_age"])
        if t - lo < 5:
            continue
        xb = lo + int(np.argmin(l[lo:t + 1])); ext = l[xb]
        if t == xb:
            continue
        swept = [v for v in levels + [x["sl"][xb]] if np.isfinite(v) and ext < v < cl[t] and l[max(a, xb - 30):xb].min(initial=np.inf) >= ext]
        if not swept:
            continue
        if other is not None and not smt(x, other, xb, a):
            continue
        g0 = max(a, xb - 60)
        g0 = g0 + int(np.argmax(x["h"][g0:xb + 1]))       # leg = highest high of the last hour down to the low
        for tf in (5, 4, 3, 2, 1):
            e, h_, l_, c_ = _bars(x, g0, t + 1, tf)
            if len(e) < 4:
                continue
            leg = np.flatnonzero(e <= xb + tf)
            tops = [l_[i - 2] for i in leg if i >= 2 and h_[i] < l_[i - 2]]
            if not tops:
                continue
            top = max(tops)
            if e[-1] == t and c_[-1] > top and not (c_[leg[-1] + 1:-1] > top).any():
                return t, ext
            break                                          # only the highest timeframe that has a gap counts
    return None


def smt(x, y, xb, a):
    """The other index did not make a new low over the previous hour when this one did (both known at xb)."""
    j = y["pos"][xb]
    k = y["pos"][max(a, xb - 60)]
    return j > k + 5 and y["l"][j - 3:j + 1].min() > y["l"][k:j - 3].min()


def box_long(x, a, b, prev, c, levels, other=None):
    m = x["min"]
    w0, w1 = (a + np.searchsorted(m[a:b], detect.hm(q)) for q in c["window"])
    e, h_, l_, c_ = _bars(x, a, w1, 15)
    s = np.r_[a, e[:-1] + 1] if len(e) else e
    for i in range(1, len(e)):
        k = e[i]
        if s[i] < w0 or k + 1 >= w1:
            continue
        lvl = x["sl"][s[i]]
        if not (l_[i] < lvl < c_[i]) or (c["trend"] and x["trend"][k] != 1):
            continue
        for t in range(k + 1, min(k + 16, w1)):
            if x["l"][t] <= l_[i]:
                break
            if x["c"][t] > c_[i]:
                return t, l_[i]
    return None


def orb_long(x, a, b, prev, c, levels, other=None):
    m = x["min"]
    r0, r1, w1 = (a + np.searchsorted(m[a:b], q) for q in (570, 570 + c["or_min"], detect.hm(c["window"][1])))
    if r1 - r0 < c["or_min"] * 0.75:
        return None
    hi, lo = x["h"][r0:r1].max(), x["l"][r0:r1].min()
    for t in range(r1, w1):
        if x["c"][t] < lo:
            return None                                    # the first break decides the side
        if x["c"][t] > hi:
            return None if c["trend"] and x["trend"][t] != 1 else (t, lo)
    return None


MODEL = {"ifvg": ifvg_long, "box": box_long, "orb": orb_long}


def levels_long(x, a, b, prev):
    """Previous New York day low, Asia (18:00-00:00) low and London (02:00-05:00) low."""
    m, l = x["min"], x["l"]
    out = []
    if prev is not None:
        p, q = prev
        out.append(l[p:q].min())
        if (m[p:q] >= 1080).any():
            out.append(l[p:q][m[p:q] >= 1080].min())
    lon = (m[a:b] >= 120) & (m[a:b] < 300)
    if lon.any():
        out.append(l[a:b][lon].min())
    return out


def trades(df: pd.DataFrame, c: dict, costs: dict, x: dict | None = None, other: pd.DataFrame | None = None) -> pd.DataFrame:
    """At most one trade per day (the earlier signal of the two sides)."""
    if c["model"] in ("noise", "orbeod", "last30"):
        return momentum(df, c, costs, x)
    x = x or context(df)
    sides = [(1, x), (-1, mirror(x))]
    ys = [None, None]
    if c.get("smt") and other is not None:
        pos = np.maximum(other.index.searchsorted(df.index, side="right") - 1, 0)
        ys = [{"pos": pos, "l": other["low"].to_numpy()}, {"pos": pos, "l": -other["high"].to_numpy()}]
    days = [s for s in day_slices(x) if x["min"][s[0]] < 570 <= x["min"][s[1] - 1]]
    rows, prev = [], None
    for a, b in days:
        sig = []
        for (side, z), y in zip(sides, ys):
            r = MODEL[c["model"]](z, a, b, prev, c, levels_long(z, a, b, prev), y)
            if r:
                sig.append((r[0], side, z, r[1]))
        prev = (a, b)
        if not sig:
            continue
        t, side, z, stop = min(sig, key=lambda q: q[0])
        xe = a + int(np.searchsorted(x["min"][a:b], detect.hm(c["exit"])))
        f = t + 1
        if f >= xe or x["t"][f] - x["t"][t] > 5 * MIN:     # no bar to trade on
            continue
        entry, sp = z["o"][f], x["spread"][f]
        risk = entry - stop
        if risk < c.get("min_risk_spreads", 5) * sp:
            continue
        tgt = entry + c["tp"] * risk
        out, why, k = (z["c"][xe - 1] - entry) / risk, "time", xe - 1
        h, l = z["h"][f:xe], z["l"][f:xe]
        si, ti = np.flatnonzero(l <= stop), np.flatnonzero(h >= tgt)
        si, ti = (si[0] if len(si) else 10**9), (ti[0] if len(ti) else 10**9)
        if si <= ti and si < 10**9:
            k = f + si; out, why = (min(stop, z["o"][k]) - entry) / risk, "stop"   # a gap through the stop fills at the open
        elif ti < 10**9:
            k = f + ti; out, why = c["tp"], "target"
        net = out - sp / risk - (costs["slip_mult"] * sp / risk if why == "stop" else 0.0)
        rows.append({"date": x["date"][a], "dir": side, "signal_time": x["ny"][t], "fill_time": x["ny"][f], "exit_time": x["ny"][k],
                     "entry": side * entry, "stop": side * stop, "target": side * tgt, "reason": why, "risk": risk,
                     "gross_r": out, "net_r": net})
    return pd.DataFrame(rows, columns=["date", "dir", "signal_time", "fill_time", "exit_time", "entry", "stop", "target",
                                       "reason", "risk", "gross_r", "net_r"])


def momentum(df: pd.DataFrame, c: dict, costs: dict, x: dict | None = None) -> pd.DataFrame:
    """Round 2 (non-ICT) intraday momentum on the cash session (09:30-16:00 New York by default). Risk unit: a hard stop at stop_adr x the mean
    range of the previous 14 sessions. Decisions use closed bars; fills are at the next bar's open.

    noise: at each half hour from 30 minutes in, go with price once it is outside open/previous close +- the 14-day mean move
           from the open at that time of day; leave when a half-hour check finds it back inside the band (after the
           idea in Zarattini, Aziz and Barbon 2024; no VWAP, HistData has no index volume).
    orbeod: first close outside the opening range within 150 minutes, held to the close or the hard stop.
    last30: trade 15:30-15:59 in the direction of the move from the previous close to 10:00 (idea of Gao et al. 2018).
    """
    x = x or context(df)
    m = x["min"]
    s0, s1 = x["session"]
    hist, rng, rows, pc = [], [], [], None
    for a, b in day_slices(x):
        i0, i1 = a + np.searchsorted(m[a:b], s0), a + np.searchsorted(m[a:b], s1)
        if i1 - i0 < s1 - s0 - 20:                                  # half days and data gaps
            continue
        o, h, l, cl, mm, sp = (x[k][i0:i1] for k in ("o", "h", "l", "c", "min", "spread"))
        at = np.clip(np.searchsorted(mm, np.arange(s0, s1), side="right") - 1, 0, None)
        ready, mv = len(rng) >= 14 and pc is not None, np.abs(cl[at] / o[0] - 1)
        if ready:
            adr, sig = np.mean(rng[-14:]), np.mean(hist[-14:], axis=0)
            risk = c["stop_adr"] * adr
            up, dn = max(o[0], pc) * (1 + c.get("band", 1) * sig), min(o[0], pc) * (1 - c.get("band", 1) * sig)
            tr = x["trend"][i0]
            plan = []                                      # (entry index, side, [exit-check indices])
            if c["model"] == "noise":
                pos = 0
                for q in range(s0 + 30, s1, 30):
                    k = at[q - s0 - 1]                        # bar that closed at q
                    z = 1 if cl[k] > up[q - s0 - 1] else -1 if cl[k] < dn[q - s0 - 1] else 0
                    if c["trend"] and z != tr:
                        z = 0
                    if z != pos:
                        if pos:
                            plan[-1][2] = k + 1
                        if z and q <= s1 - 30:
                            plan.append([k + 1, z, len(o) - 1])
                        pos = z
            elif c["model"] == "orbeod":
                r1 = np.searchsorted(mm, s0 + c["or_min"]); e = np.searchsorted(mm, s0 + 150)
                hit = np.flatnonzero((cl[r1:e] > h[:r1].max()) | (cl[r1:e] < l[:r1].min()))
                if len(hit):
                    k = r1 + hit[0]; z = 1 if cl[k] > h[:r1].max() else -1
                    if not c["trend"] or z == tr:
                        plan.append([k + 1, z, len(o) - 1])
            else:
                z = int(np.sign(cl[at[29]] - pc))
                if z and (not c["trend"] or z == tr):
                    plan.append([at[s1 - s0 - 31] + 1, z, len(o) - 1])
            for f, z, e in plan:
                if f >= len(o) - 1 or e <= f:
                    continue
                entry = o[f]
                stop, tgt = entry - z * risk, entry + z * c["tp"] * risk if c.get("tp") else None
                out, why, kx = None, "time", e
                for k in range(f, e):
                    if (l[k] <= stop) if z == 1 else (h[k] >= stop):
                        px = min(stop, o[k]) if z == 1 else max(stop, o[k])
                        out, why, kx = z * (px - entry) / risk, "stop", k
                        break
                    if tgt is not None and ((h[k] >= tgt) if z == 1 else (l[k] <= tgt)):
                        out, why, kx = c["tp"], "target", k
                        break
                if out is None:
                    out = z * (o[e] - entry) / risk
                net = out - sp[f] / risk - (costs["slip_mult"] * sp[f] / risk if why == "stop" else 0.0)
                rows.append({"date": x["date"][a], "dir": z, "signal_time": x["ny"][i0 + f - 1], "fill_time": x["ny"][i0 + f],
                             "exit_time": x["ny"][i0 + kx], "entry": entry, "stop": stop, "target": tgt, "reason": why,
                             "risk": risk, "gross_r": out, "net_r": net})
        hist.append(mv); rng.append(h.max() - l.min()); pc = cl[-1]
    return pd.DataFrame(rows, columns=["date", "dir", "signal_time", "fill_time", "exit_time", "entry", "stop", "target",
                                       "reason", "risk", "gross_r", "net_r"])


def st(j: pd.DataFrame) -> dict:
    """t is computed on daily sums because the two indices trade together."""
    if len(j) < 3:
        return {"n": len(j)}
    d = j.groupby("date")["net_r"].sum()
    r = j["net_r"]
    return {"n": len(j), "win": round(100 * float((r > 0).mean()), 1), "gross": round(float(j["gross_r"].mean()), 3),
            "net": round(float(r.mean()), 3), "total": round(float(r.sum()), 1), "t": round(float(d.mean() / d.std() * np.sqrt(len(d))), 2)}


def run(cfg: dict, out_root: Path = Path("results/ict")) -> Path:
    from arbbot.ict.run import _years
    dc = cfg["data"]
    out = out_root / f"{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}-prop-{hashlib.sha1(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:6]}"
    out.mkdir(parents=True)
    dfs = {}
    for m in dc["symbols"]:
        df = histdata.load(m["symbol"], _years(dc), Path(dc["cache"]), m["assumed_spread"], tuple(m["price_range"]))
        dfs[m["symbol"]] = df[(df.index >= pd.Timestamp(dc["start"], tz="UTC")) & (df.index < pd.Timestamp(dc["end"], tz="UTC") + pd.Timedelta(days=1))]
    syms = list(dfs)
    ctx = {s: context(dfs[s]) for s in syms}
    a, b = (pd.Timestamp(q).date() for q in cfg["periods"]["development"])
    J, rows = {}, []
    for c in cfg["candidates"]:
        for s in syms:
            J[c["name"], s] = trades(dfs[s], c, cfg["costs"], ctx[s], dfs[syms[1 - syms.index(s)]] if len(syms) == 2 else None).assign(market=s)
        j = pd.concat([J[c["name"], s] for s in syms])
        d = j[(j["date"] >= a) & (j["date"] <= b)]
        per = {s: st(d[d["market"] == s]) for s in syms}
        rows.append({"candidate": c["name"], **st(d), "min_market_net": min(v.get("net", -9) for v in per.values())})
    sel = cfg["selection"]
    ok = [r for r in rows if r.get("t", -9) >= sel["min_t"] and r["min_market_net"] > 0 and r["win"] >= sel["min_win"] and r["n"] >= sel["min_trades"]]
    best = max(ok, key=lambda r: r["t"])["candidate"] if ok else None
    L = [f"# Prop-model search\n\n{cfg['label']}\n\n## Development only ({a} to {b})\n",
         "| Candidate | Trades | Win% | Gross R | Net R | Total R | t (daily) | Worst market net R |", "|---|---|---|---|---|---|---|---|"]
    L += [f"| {r['candidate']} | {r['n']} | {r.get('win')} | {r.get('gross')} | {r.get('net')} | {r.get('total')} | {r.get('t')} | {r['min_market_net']} |" for r in rows]
    L += ["", f"Chosen: {best}"]
    if best:                                               # the holdout is read only for a candidate that qualified
        j = pd.concat([J[best, s] for s in syms])
        L += ["", "| Period | Stats |", "|---|---|"]
        for k, (p, q) in cfg["periods"].items():
            z = j[(j["date"] >= pd.Timestamp(p).date()) & (j["date"] <= pd.Timestamp(q).date())]
            L.append(f"| {k} | {st(z)} |")
        j.to_csv(out / f"journal_{best}.csv", index=False)
        L += prop.report(j, cfg["prop"])
    (out / "report.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))
    return out
