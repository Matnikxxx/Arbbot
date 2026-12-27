"""Inversion fair value gap (IFVG) setups with top-down context, from seven videos supplied by the user. [Experimental]

`setups` lists every inversion on one entry timeframe with the context the videos ask for, `play` trades each one under a
set of stops, targets and break-even rules, and `pick` keeps one position at a time. Written for longs; shorts are longs on
mirrored prices. A long inversion: a bearish gap (low of bar i-2 above high of bar i) and the first later close above it.

Timing: features use bars closed by the signal bar's close. The fill is the open of the next one-minute bar. In every
minute the stop is checked before the target, and a target needs a trade through it. The stop moves to
break-even after a one-minute close beyond the trigger, so no order of events inside a minute is assumed.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

MIN = 60_000_000_000
STOPS, RRS, BES = ("swing", "gap"), (1.0, 1.5, 2.0, 3.0), (0.0, 0.3, 0.5, 1.0)
EXITS = [(s, r, b) for s in STOPS for r in RRS for b in BES if b < r] + [(s, "liq", b) for s in STOPS for b in (0.0, 0.5, 1.0)]
EXITS += [("swing", 20.0, b) for b in (0.0, 1.0)]                       # no target: out at 15:55


def arrays(df: pd.DataFrame) -> dict:
    ny = df.index.tz_convert("America/New_York").tz_localize(None)
    sess = (ny + pd.Timedelta(hours=6)).normalize()                     # the 18:00 open starts the next trading day
    x = {k[0]: df[k].to_numpy(float) for k in ("open", "high", "low", "close")}
    return x | {"t": df.index.as_unit("ns").asi8, "m": np.asarray(ny.hour * 60 + ny.minute), "day": np.asarray(sess.as_unit("ns").asi8)}


def mirror(x: dict) -> dict:
    return {**x, "o": -x["o"], "h": -x["l"], "l": -x["h"], "c": -x["c"]}


def bars(x: dict, tf: int) -> dict:
    """Clock-aligned bars: s, e are the first and last one-minute index of each."""
    k = x["t"] // (tf * MIN)
    s = np.r_[0, np.flatnonzero(k[1:] != k[:-1]) + 1]
    e = np.r_[s[1:], len(k)] - 1
    return {"s": s, "e": e, "o": x["o"][s], "h": np.maximum.reduceat(x["h"], s), "l": np.minimum.reduceat(x["l"], s), "c": x["c"][e],
            "end": (k[s] + 1) * tf * MIN}                               # the moment the bar is known


def open_gaps(b: dict, keep: int = 100) -> list:
    """Bullish gaps still open after each bar closes, as (bottom, top). A close below the bottom ends a gap."""
    act, out = [], []
    for i in range(len(b["s"])):
        act = [g for g in act if b["c"][i] >= g[0] and i - g[2] <= keep]
        if i > 1 and b["l"][i] > b["h"][i - 2]:
            act.append((b["h"][i - 2], b["l"][i], i))
        out.append(tuple(g[:2] for g in act))
    return out


def untaken(h: np.ndarray, keep: int = 72) -> list:
    """Two-bar swing highs not yet traded through, known at each bar's close: newest is lowest (a stack of stops)."""
    act, out = [], []
    for i in range(len(h)):
        while act and act[-1][0] <= h[i]:
            act.pop()
        p = i - 2
        if p >= 2 and h[p] > max(h[p - 2], h[p - 1], h[p + 1], h[i]):
            while act and act[-1][0] <= h[p]:
                act.pop()
            act.append((h[p], p))
        out.append(tuple(v for v, q in act if i - q <= keep))
    return out


def context(x: dict) -> dict:
    """Higher-timeframe state shared by all entry timeframes, for longs."""
    z = {"b5": bars(x, 5)}
    z["high5"], z["low5"] = untaken(z["b5"]["h"]), untaken(-z["b5"]["l"])
    for tf in (15, 60, 240):
        b = z[f"b{tf}"] = bars(x, tf)
        z[f"g{tf}"] = open_gaps(b)
    for tf, n in ((15, 50), (60, 50), (240, 20)):
        c = pd.Series(z[f"b{tf}"]["c"]); z[f"ema{tf}"] = np.sign(c - c.ewm(span=n, adjust=False, min_periods=n).mean()).fillna(0).to_numpy()
    d, first = np.unique(x["day"], return_index=True)
    z["d0"], z["days"] = np.r_[first, len(x["t"])], d
    hi, lo, cl = np.maximum.reduceat(x["h"], first), np.minimum.reduceat(x["l"], first), x["c"][z["d0"][1:] - 1]
    z["ph"], z["pl"] = np.r_[np.nan, hi[:-1]], np.r_[np.nan, lo[:-1]]
    s = pd.Series(cl)
    for n in (20, 50, 200):
        z[f"sma{n}"] = np.sign(s - s.rolling(n).mean()).shift().fillna(0).to_numpy()
    z["adr"] = pd.Series(hi - lo).rolling(14).mean().shift().to_numpy()
    z["yday"] = np.sign(s.diff()).shift().fillna(0).to_numpy()
    return z


def setups(x: dict, z: dict, tf: int, side: int, spx: np.ndarray | None = None, hours=(120, 900), max_bars: int = 12) -> pd.DataFrame:
    """Every first close through a bearish gap. `spx`: the other index's lows (mirrored for shorts) on the same minutes."""
    b, m, h, l, c = bars(x, tf), x["m"], x["h"], x["l"], x["c"]
    rows = []
    gaps = np.flatnonzero((b["l"][:-2] > b["h"][2:]) & (b["end"][2:] - b["end"][:-2] == 2 * tf * MIN)) + 2
    k5, tend = z["b5"]["end"], x["t"] + MIN
    done = {}
    for i in gaps:
        top, bot = b["l"][i - 2], b["h"][i]
        j1 = min(i + 1 + max_bars, len(b["c"]))
        up = np.flatnonzero(b["c"][i + 1:j1] > top)
        if not len(up):
            continue
        j = i + 1 + int(up[0]); t = int(b["e"][j])
        if not hours[0] <= m[t] < hours[1] or x["day"][t] != x["day"][b["s"][i - 2]] or b["end"][j] != tend[t] or t + 1 >= len(c):
            continue
        if x["t"][t + 1] - x["t"][t] > 3 * MIN:
            continue
        s0 = int(b["s"][i - 2])
        xb = s0 + int(np.argmin(l[s0:t + 1])); ext, now = l[xb], c[t]
        old = done.get(j)                                               # several gaps closed through by one bar: keep the highest
        if old is not None and old >= top:
            continue
        d = int(np.searchsorted(z["d0"], t, side="right") - 1); a = int(z["d0"][d])
        leg = max(a, s0 - 10 * tf); q0 = leg + int(np.argmax(h[leg:xb + 1]))   # the down leg starts at its high
        sw = {}
        lv = {"pd": (z["pl"][d], a)}
        dm = m[a:t + 1]
        for n, lo_, hi_ in (("asia", 1080, 1440), ("lon", 120, 300), ("on", 0, 570)):
            u = a + np.flatnonzero((dm >= lo_) & (dm < hi_))
            if len(u) and u[-1] < q0 and m[t] >= hi_ % 1440:
                lv[n] = (l[u].min(), int(u[-1]) + 1)
        for n in ("pd", "asia", "lon", "on"):
            v, k0 = lv.get(n, (np.nan, 0))
            sw[n] = bool(ext < v < now and (q0 <= k0 or l[k0:q0].min() > v))    # first run on that level
        k = int(np.searchsorted(k5, x["t"][q0], side="right") - 1)
        lows = [-v for v in z["low5"][k] if ext < -v < now] if k >= 0 else []
        sw["m5"] = len(lows)
        for g in (15, 60, 240):
            kk = int(np.searchsorted(z[f"b{g}"]["end"], x["t"][xb], side="right") - 1)
            sw[f"tap{g}"] = bool(kk >= 0 and any(p <= now and p <= ext <= q or l[q0:xb + 1].min() <= q and ext >= p for p, q in z[f"g{g}"][kk]))
            kk = int(np.searchsorted(z[f"b{g}"]["end"], tend[t], side="right") - 1)
            sw[f"ema{g}"] = int(z[f"ema{g}"][kk])
        k = int(np.searchsorted(k5, tend[t], side="right") - 1)
        seen = h[z["b5"]["e"][k] + 1:t + 1].max(initial=-np.inf)
        ups = [v for v in z["high5"][k] if v > max(now, seen)]
        r = b["h"][j] - b["l"][j]
        smt = False
        if spx is not None:
            p0 = max(a, q0 - 90)
            if q0 - p0 > 20 and np.isfinite(spx[p0:q0]).any() and np.isfinite(spx[q0:t + 1]).any():
                smt = bool(ext < l[p0:q0].min() and np.nanmin(spx[q0:t + 1]) > np.nanmin(spx[p0:q0]))
        w = l[a:t + 1].min(); hh = h[a:t + 1].max()
        mo = a + int(np.searchsorted(m[a:t + 1] < 1080, True))          # first minute at or after midnight
        done[j] = top
        rows.append({"t": t, "tf": tf, "side": side, "date": x["day"][t], "min": int(m[t]) + 1, "ext": ext, "gap_top": top, "gap_bot": bot,
                     "close": now, "speed": j - i, "body": (b["c"][j] - b["o"][j]) / r if r > 0 else 0.0, "over": (now - top) / max(now - ext, 1e-9),
                     "drop": (h[q0] - ext) / z["adr"][d], "risk_adr": (now - ext) / z["adr"][d], "stack": len(ups), "near": ups[-1] if ups else np.nan, "far": ups[0] if ups else np.nan,
                     "mid": int(np.sign(now - x["o"][mo])) if mo <= t else 0, "pos": (now - w) / max(hh - w, 1e-9), "smt": smt,
                     "sma20": z["sma20"][d], "sma50": z["sma50"][d], "sma200": z["sma200"][d], "yday": z["yday"][d], **{f"sw_{n}" if n in ("pd", "asia", "lon", "on", "m5") else n: v for n, v in sw.items()}})
    out = pd.DataFrame(rows)
    return out.sort_values("gap_top").drop_duplicates("t", keep="last").sort_values("t").reset_index(drop=True) if len(out) else out


def play(x: dict, s: pd.DataFrame, cost: float, exits=EXITS, flat: int = 955) -> pd.DataFrame:
    """Net result in R of each setup under each exit, and the minute index where it ended. `cost` is a fraction of price."""
    o, h, l, c, m, day = (x[k] for k in ("o", "h", "l", "c", "m", "day"))
    R, E = np.full((len(s), len(exits)), np.nan), np.full((len(s), len(exits)), -1)
    for n, (t, ext, bot, near) in enumerate(zip(s["t"].to_numpy(), s["ext"].to_numpy(), s["gap_bot"].to_numpy(), s["near"].to_numpy())):
        f = t + 1
        stop_at = min(f + 1000, len(o))
        u = np.flatnonzero((day[f:stop_at] != day[t]) | (m[f:stop_at] == flat))
        z = f + int(u[0]) if len(u) else stop_at - 1                    # flat at the open of the 15:55 bar, or the last bar before a gap in the data
        if day[z] != day[t]:
            z -= 1
        if z <= f:
            continue
        en, H, L, C = o[f], h[f:z], l[f:z], c[f:z]
        run, dip = np.maximum.accumulate(H), np.minimum.accumulate(L)
        fee = cost * abs(en)
        for q, (st, rr, be) in enumerate(exits):
            stop = ext if st == "swing" else bot
            risk = en - stop
            if risk < 4 * fee:                                          # cost above a quarter of the risk: not tradable
                continue
            tgt = near if rr == "liq" else en + rr * risk
            if not tgt > en + .5 * risk:
                continue
            ks = int(np.searchsorted(-dip, -stop)); kt = int(np.searchsorted(run, tgt, side="right"))
            size = z - f
            hit = np.flatnonzero(C >= en + be * risk) if be else ()
            kb = int(hit[0]) if len(hit) else size
            if kb < min(ks, kt, size):
                w = np.flatnonzero(L[kb + 1:] <= en)
                k0 = kb + 1 + int(w[0]) if len(w) else size
                if k0 <= kt and k0 < size:
                    g, k = (min(en, o[f + k0]) - en) / risk, k0
                elif kt < size:
                    g, k = (tgt - en) / risk, kt
                else:
                    g, k = (o[z] - en) / risk, size
            elif ks <= kt and ks < size:
                g, k = (min(stop, o[f + ks] if ks else stop) - en) / risk, ks
            elif kt < size:
                g, k = (tgt - en) / risk, kt
            else:
                g, k = (o[z] - en) / risk, size
            R[n, q], E[n, q] = g - fee / risk, f + k
    name = ["%s_%s_%s" % e for e in exits]
    return pd.concat([s, pd.DataFrame(R, columns=name, index=s.index), pd.DataFrame(E, columns=["end_" + n for n in name], index=s.index)], axis=1)


def pick(s: pd.DataFrame, ex: str, per_day: int = 1, stop_after_win: bool = False) -> pd.DataFrame:
    """One position at a time, at most `per_day` a day, earliest signal first; a bigger timeframe wins a tie."""
    s = s[s[ex].notna()].sort_values(["t", "tf"], ascending=[True, False])
    keep, day, n, free, won = [], None, 0, -1, False
    for i, t, d, r, e in zip(s.index, s["t"].to_numpy(), s["date"].to_numpy(), s[ex].to_numpy(), s["end_" + ex].to_numpy()):
        if d != day:
            day, n, won = d, 0, False
        if n >= per_day or t < free or (won and stop_after_win):
            continue
        keep.append(i); n += 1; free = e; won = r > 0
    q = s.loc[keep]
    return pd.DataFrame({"date": pd.to_datetime(q["date"]), "side": q["side"], "tf": q["tf"], "min": q["min"], "t": q["t"], "end": q["end_" + ex], "r": q[ex]})


def table(df: pd.DataFrame, cost: float, other: pd.DataFrame | None = None, tfs=(1, 2, 3, 5), workers: int = 4, exits=EXITS) -> pd.DataFrame:
    """All setups on all entry timeframes and both sides, played out."""
    from concurrent.futures import ProcessPoolExecutor
    y = other[["high", "low"]].reindex(df.index) if other is not None else None
    jobs = [(df, y, tf, side, cost, exits) for tf in tfs for side in (1, -1)]
    with ProcessPoolExecutor(workers) as ex:
        out = list(ex.map(_one, jobs))
    return pd.concat([o for o in out if len(o)], ignore_index=True)


def _one(a):
    df, y, tf, side, cost, exits = a
    x = arrays(df)
    if side < 0:
        x = mirror(x)
    s = setups(x, context(x), tf, side, None if y is None else (y["low"] if side > 0 else -y["high"]).to_numpy())
    return play(x, s, cost, exits) if len(s) else s


def select(s: pd.DataFrame, c: dict) -> pd.DataFrame:
    """The setups a rule accepts. `bias` names must be positive (with the trend, for the side traded)."""
    m = s["tf"].isin(c["tfs"]) & (s["min"] >= 570) & (s["min"] < c["until"])
    if c["sweep"]:
        m &= (s["sw_m5"] > 0) | s["sw_pd"] | s["sw_asia"] | s["sw_lon"] | s["sw_on"]
    if c["tap"]:
        m &= s["tap15"] | s["tap60"] | s["tap240"]
    m &= (s["stack"] >= c["stack"]) & (s["pos"] >= c["pos"])
    for b in c["bias"]:
        m &= s[b] > 0
    return s[m]


def cash_days(df: pd.DataFrame) -> pd.DataFrame:
    """09:30 to 16:00 New York bars; days with fewer than 200 minutes are left out."""
    ny = df.index.tz_convert("America/New_York").tz_localize(None)
    m = ny.hour * 60 + ny.minute
    k = np.asarray((m >= 570) & (m < 960) & (ny.weekday < 5))
    b = df[k].groupby(ny[k].normalize()).agg(o=("open", "first"), h=("high", "max"), l=("low", "min"), c=("close", "last"), n=("close", "size"))
    return b[b["n"] > 200]


def dips(b: pd.DataFrame, cost: float = 2e-4, finance: float = 0.06) -> dict:
    """Cards 25 and 27 on US100 daily bars, bought and sold at the next open. `r` is the return on the position."""
    o, c, d = b["o"].to_numpy(), b["c"].to_numpy(), b.index
    ma5, dn = b["c"].rolling(5).mean().to_numpy(), b["c"].diff() < 0
    rules = {"bounce": (((b["c"] - b["l"]) / (b["h"] - b["l"]) < 0.5).to_numpy(), lambda j: c[j] > c[j - 1]),
             "down3": ((dn & dn.shift(fill_value=False) & dn.shift(2, fill_value=False)).to_numpy(), lambda j: c[j] > ma5[j])}
    res = {}
    for n, (sig, out) in rules.items():
        rows, i = [], 210
        while i < len(c) - 2:
            if not sig[i]:
                i += 1
                continue
            j = i + 1
            while j < len(c) - 2 and not out(j) and j - i < 10:
                j += 1
            rows.append((d[i + 1], d[j + 1], o[j + 1] / o[i + 1] - 1 - cost - finance * (d[j + 1] - d[i + 1]).days / 365))
            i = j
        res[n] = pd.DataFrame(rows, columns=["date", "sold", "r"])
    return res


def parts(df: pd.DataFrame, cfg: dict, cost: float, workers: int = 4) -> dict:
    """Trades of each frozen rule."""
    exits = [(a, b if b == "liq" else float(b), float(c)) for a, b, c in (r["exit"].split("_") for r in cfg["rules"].values())]
    s = table(df, cost, tfs=sorted({t for r in cfg["rules"].values() for t in r["tfs"]}), workers=workers, exits=list(dict.fromkeys(exits)))
    b = cash_days(df)
    weak = ((b["c"] - b["l"]) / (b["h"] - b["l"])).shift().reindex(pd.to_datetime(s["date"])).to_numpy()
    s["weak"] = np.where(s["side"] > 0, weak < 0.5, weak > 0.5).astype(int)     # the day before closed weak (strong, for shorts)
    p = {n: pick(select(s, r), r["exit"], r["per_day"]).assign(sold=lambda q: q["date"]) for n, r in cfg["rules"].items()}
    return p | dips(b)


def stats(q: pd.DataFrame, a: str, b: str) -> dict:
    r = q.loc[(q["date"] >= a) & (q["date"] <= b), "r"]
    unit = 100 if len(q.columns) == 3 else 1                                    # the dip rules report percent, the others R
    w, x = (r > 0).sum(), (r < -0.3).sum() if unit == 1 else (r < 0).sum()
    return {"trades": len(r), "win_pct": round(100 * w / len(r), 1), "not_losing_pct": round(100 * (1 - x / len(r)), 1), "avg": round(unit * r.mean(), 3),
            "t": round(r.mean() / r.std() * len(r) ** 0.5, 2), "per_week": round(len(r) / ((pd.Timestamp(b) - pd.Timestamp(a)).days / 7), 2)}


def account(p: dict, size: dict, a: str, b: str) -> pd.Series:
    """Daily account return, booked on the day a trade is closed."""
    r = pd.concat([v.groupby("sold")["r"].sum() * size[n] for n, v in p.items() if n in size], axis=1).sum(axis=1)
    return r[(r.index >= a) & (r.index <= b)]


def describe(r: pd.Series, a: str, b: str) -> dict:
    e = (1 + r).cumprod()
    m = r.groupby(r.index.to_period("M")).sum().reindex(pd.period_range(a, b, freq="M")).fillna(0)
    y = (m < 0).groupby(m.index.year).sum()
    return {"total_pct": round(100 * (e.iloc[-1] - 1), 1), "per_year_pct": round(100 * (e.iloc[-1] ** (12 / len(m)) - 1), 1), "worst_drop_pct": round(100 * (e / e.cummax().clip(lower=1) - 1).min(), 1),
            "sharpe": round(m.mean() / m.std() * 12 ** 0.5, 2), "t": round(m.mean() / m.std() * len(m) ** 0.5, 2), "losing_months": {int(k): int(v) for k, v in y.items()}}


def run(cfg: dict):
    from pathlib import Path
    from arbbot.ict import histdata
    from arbbot.ict.run import _years
    m = cfg["market"]
    df = histdata.load(m["symbol"], _years(cfg["data"]), Path(cfg["data"]["cache"]), 0, tuple(m["price_range"]))
    L = [f"# IFVG ROUND\n\n{cfg['label']}\n", f"Data {df.index[0].date()} to {df.index[-1].date()}."]
    for mult in cfg["cost_mult"]:
        p = parts(df, cfg, cfg["cost"] * mult)
        L += ["", f"## Costs x{mult}", "", "| Part | Period | Result (R a trade; % of the position for bounce and down3) |", "|---|---|---|"]
        L += [f"| {n} | {k} | {stats(v, *ab)} |" for n, v in p.items() for k, ab in cfg["periods"].items()]
        for n, size in cfg["accounts"].items():
            L += ["", f"### Account {n}: {size}", ""] + [f"- {k}: {describe(account(p, size, *ab), *ab)}" for k, ab in cfg["periods"].items()]
            r = account(p, size, "2012-01-01", "2030-01-01")
            if mult == 1:
                for f, z in (("Y", "2012"), ("M", "2025-01"), ("W", "2026-10-26")):
                    g = (1 + r).groupby(r.index.to_period(f)).prod() - 1
                    L += ["", "| Period | Account % |", "|---|---|"] + [f"| {i} | {100 * v:.2f} |" for i, v in g[g.index >= pd.Period(z, f)].items()]
    out = Path(cfg["out"]); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L + ["", "END OF ROUND"]) + "\n")
    print("\n".join(L))
    return out
