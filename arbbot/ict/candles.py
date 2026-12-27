"""State of every one-minute candle, top down (day, 4h, 1h, 15m, 5m, 1m), and a miner for multi-step patterns. [Experimental]

`facts` turns each minute into yes/no facts, all written for a long; shorts are longs on mirrored prices. Everything is
known at the minute's close; bigger candles count only once closed, except the running candle's open and extremes so far.
`outcomes` trades every minute: in at the next open, stop and target at fixed shares of the 14-day average range.
`mine` scores every trigger with up to three facts, on one entry per trigger and `gap` minutes.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from arbbot.ict.ifvg import MIN, arrays, bars, mirror

EXITS = {"a": (0.15, 0.15), "b": (0.15, 0.30), "c": (0.30, 0.30)}
SWING = {"a": (0.5, 0.5), "b": (0.5, 1.0), "c": (1.0, 1.0)}          # held up to five days
HOURS = {"asia": (1200, 1440), "midnight": (0, 120), "london": (120, 300), "pre": (300, 510), "news": (510, 570), "open": (570, 600), "am": (600, 660),
         "late_am": (660, 720), "lunch": (720, 810), "pm": (810, 870), "close": (870, 945)}


def ffill(v: np.ndarray) -> np.ndarray:
    i = np.where(np.isfinite(v), np.arange(len(v)), 0)
    return v[np.maximum.accumulate(i)]


def roll(v, n, how):
    return getattr(pd.Series(v).rolling(n, min_periods=1), how)().to_numpy()


def swings(b: dict) -> tuple[np.ndarray, np.ndarray]:
    """Last two-bar swing high and low confirmed at each bar's close."""
    h, l = b["h"], b["l"]
    sh, sl = np.full(len(h), np.nan), np.full(len(h), np.nan)
    p = np.arange(2, len(h) - 2)
    up = (h[p] > h[p - 1]) & (h[p] > h[p - 2]) & (h[p] > h[p + 1]) & (h[p] >= h[p + 2])
    dn = (l[p] < l[p - 1]) & (l[p] < l[p - 2]) & (l[p] < l[p + 1]) & (l[p] <= l[p + 2])
    sh[p[up] + 2], sl[p[dn] + 2] = h[p[up]], l[p[dn]]
    return ffill(sh), ffill(sl)


def structure(b: dict) -> np.ndarray:
    """+1 after a close above the last swing high, -1 after a close below the last swing low."""
    sh, sl = swings(b)
    s = np.where(b["c"] > np.r_[np.nan, sh[:-1]], 1.0, np.where(b["c"] < np.r_[np.nan, sl[:-1]], -1.0, np.nan))
    return np.nan_to_num(ffill(s))


def gap_zone(b: dict, side: int, keep: int = 60) -> tuple[np.ndarray, np.ndarray]:
    """Newest open gap (bottom, top) at each bar's close. side 1: bullish, ended by a close below it; -1: bearish."""
    lo, hi, act = np.full(len(b["c"]), np.nan), np.full(len(b["c"]), np.nan), []
    h, l, c = b["h"].tolist(), b["l"].tolist(), b["c"].tolist()
    for i in range(2, len(c)):
        if act:
            act = [g for g in act if (c[i] >= g[0] if side > 0 else c[i] <= g[1]) and i - g[2] <= keep]
        if side > 0 and l[i] > h[i - 2]:
            act.append((h[i - 2], l[i], i))
        elif side < 0 and h[i] < l[i - 2]:
            act.append((h[i], l[i - 2], i))
        if act:
            lo[i], hi[i] = act[-1][:2]
    return lo, hi


def calendar(x: dict) -> dict:
    d, at = np.unique(x["day"], return_inverse=True)
    D = pd.DatetimeIndex(d.astype("datetime64[ns]"))
    n = pd.Series(range(len(D)), D).groupby(D.to_period("M"))
    k = n.cumcount().to_numpy(); d0 = D.to_numpy().astype("datetime64[D]")
    r = np.busday_count(d0 + 1, (d0.astype("datetime64[M]") + 1).astype("datetime64[D]"))      # weekdays left in the month
    fri = D + pd.to_timedelta(4 - D.weekday, unit="D")
    nfp = (D.weekday == 4) & (D.day <= 7)                               # first Friday: the usual payrolls day, not a verified calendar
    F = {**{w: D.weekday == i for i, w in enumerate(("mon", "tue", "wed", "thu", "fri"))}, "nfp_day": nfp, "after_nfp": np.r_[False, nfp[:-1]],
         "before_nfp": (D.weekday == 3) & (fri.day <= 7), "nfp_week": fri.day <= 7, "opex_week": (fri.day >= 15) & (fri.day <= 21),
         "month_start": k < 3, "month_end": r < 3}
    return {k_: np.asarray(v)[at] for k_, v in F.items()} | {k_: (x["m"] >= a) & (x["m"] < b) for k_, (a, b) in HOURS.items()} | {"macro": (x["m"] % 60 >= 50) | (x["m"] % 60 < 10)}


def facts(x: dict, y: np.ndarray | None = None) -> tuple[dict, dict, np.ndarray]:
    """(facts, triggers, day range) for longs. `y`: lows of a sister market on the same minutes, for SMT."""
    o, h, l, c, m, day, end = x["o"], x["h"], x["l"], x["c"], x["m"], x["day"], x["t"] + MIN
    n, idx = len(c), np.arange(len(c))
    F, T = {}, {}
    # days
    days, first, at = np.unique(day, return_index=True, return_inverse=True)
    H, L, C, O = np.maximum.reduceat(h, first), np.minimum.reduceat(l, first), c[np.r_[first[1:], n] - 1], o[first]
    S = pd.DataFrame({"h": H, "l": L, "c": C, "o": O}); R = S["h"] - S["l"]
    adr = R.rolling(14).mean().shift().to_numpy()[at]
    D = {"D_trend_up": S.c > S.c.ewm(span=20).mean(), "D_trend_dn": S.c < S.c.ewm(span=20).mean(), "D_candle_up": S.c > S.o, "D_candle_dn": S.c < S.o,
         "D_close_top": (S.c - S.l) > .7 * R, "D_close_bot": (S.c - S.l) < .3 * R, "D_swept_low_back": (S.l < S.l.shift()) & (S.c > S.l.shift()), "D_swept_high_back": (S.h > S.h.shift()) & (S.c < S.h.shift()),
         "D_broke_up": S.c > S.h.shift(), "D_broke_dn": S.c < S.l.shift(), "D_inside": (S.h < S.h.shift()) & (S.l > S.l.shift()), "D_wide": R > 1.3 * R.rolling(14).mean(), "D_narrow": R < .7 * R.rolling(14).mean(),
         "D_3up": (S.c.diff() > 0).rolling(3).sum() == 3, "D_3dn": (S.c.diff() < 0).rolling(3).sum() == 3, "D_discount": (S.c - S.l.rolling(20).min()) < .35 * (S.h.rolling(20).max() - S.l.rolling(20).min()),
         "D_premium": (S.c - S.l.rolling(20).min()) > .65 * (S.h.rolling(20).max() - S.l.rolling(20).min())}
    F |= {k: v.shift(fill_value=False).to_numpy(bool)[at] for k, v in D.items()}
    runh, runl = (getattr(pd.Series(v).groupby(at), a)().to_numpy() for v, a in ((h, "cummax"), (l, "cummin")))
    F["range_used"], F["range_left"] = (runh - runl) > .9 * adr, (runh - runl) < .45 * adr
    F["low_of_day"], F["high_of_day"] = (c - runl) < .25 * (runh - runl), (c - runl) > .75 * (runh - runl)
    # opens
    wk = pd.DatetimeIndex(days.astype("datetime64[ns]")).to_period("W").astype(str).to_numpy(); wf = np.r_[True, wk[1:] != wk[:-1]]
    def open_at(minute):
        v = np.full(n, np.nan); s = (m >= minute) & (m < 1080); f = s & ~np.r_[False, s[:-1] & (day[1:] == day[:-1])]; v[f] = o[f]
        q = ffill(v); q[~s] = np.nan
        return q
    opens = {"week": np.repeat(O[np.maximum.accumulate(np.where(wf, np.arange(len(days)), 0))], np.diff(np.r_[first, n])), "midnight": open_at(0), "830": open_at(510), "930": open_at(570)}
    for k, v in opens.items():
        F[f"above_{k}_open"], F[f"below_{k}_open"] = c > v, c < v
    # levels: value, and the minute from which it is known
    wkid = np.cumsum(wf) - 1; WH, WL = pd.Series(H).groupby(wkid).max().shift().to_numpy(), pd.Series(L).groupby(wkid).min().shift().to_numpy()
    lev = {"PD": (np.r_[np.nan, H[:-1]][at], np.r_[np.nan, L[:-1]][at], np.ones(n, bool)), "PW": (WH[wkid][at], WL[wkid][at], np.ones(n, bool))}
    for k, a, b in (("asia", 1080, 1440), ("london", 120, 300), ("am", 570, 720)):
        s = (m >= a) & (m < b); hh = pd.Series(np.where(s, h, np.nan)).groupby(at).cummax().groupby(at).ffill().to_numpy(); ll = pd.Series(np.where(s, l, np.nan)).groupby(at).cummin().groupby(at).ffill().to_numpy()
        after = (m >= b) & (m < 1080) if b < 1440 else m < 1080
        lev[k] = (hh, ll, after & np.isfinite(hh))
    for k, (hv, lv, ok) in lev.items():
        for nm, hit, back in (("low", ok & (l < lv), c > lv), ("high", ok & (h > hv), c < hv)):
            g = pd.Series(np.where(hit, idx, np.nan)); last = g.groupby(at).ffill().to_numpy(); fst = g.groupby(at).transform("first").to_numpy()
            taken = np.isfinite(last) & (fst <= idx)
            F[f"{k}_{nm}_swept_1h_back"] = taken & (idx - fst <= 60) & back
            F[f"{k}_{nm}_swept_earlier_back"] = taken & (idx - fst > 60) & back
            F[f"{k}_{nm}_broken"] = taken & ~back & (c != (lv if nm == "low" else hv))
            F[f"{k}_{nm}_untouched"] = ok & ~taken
    # 4h, 1h, 15m, 5m
    st = {}
    for tf, nm in ((240, "4h"), (60, "1h"), (15, "15m"), (5, "5m")):
        b = bars(x, tf); j = np.searchsorted(b["end"], end, side="right") - 1; z = lambda v: np.where(j >= 0, np.asarray(v)[np.maximum(j, 0)], 0)
        rg = b["h"] - b["l"]; av = roll(rg, 20, "mean"); s = structure(b); st[nm] = z(s); ema = pd.Series(b["c"]).ewm(span=20).mean().to_numpy()
        pl, ph = np.r_[np.nan, b["l"][:-1]], np.r_[np.nan, b["h"][:-1]]; body = b["c"] - b["o"]
        hi, lo = roll(b["h"], 24, "max"), roll(b["l"], 24, "min"); q = (c - z(lo)) / np.maximum(z(hi) - z(lo), 1e-12)
        G = {"trend_up": z(b["c"] > ema) > 0, "trend_dn": z(b["c"] < ema) > 0, "structure_up": st[nm] > 0, "structure_dn": st[nm] < 0, "candle_swept_low_back": z((b["l"] < pl) & (b["c"] > pl)) > 0, "candle_swept_high_back": z((b["h"] > ph) & (b["c"] < ph)) > 0,
             "push_up": z(body > 1.2 * av) > 0, "push_dn": z(body < -1.2 * av) > 0, "discount": q < .35, "premium": q > .65, "small": z(rg < .6 * av) > 0}
        for sd, w in ((1, "bull"), (-1, "bear")):
            a, t = (z(v) for v in gap_zone(b, sd)); G[f"in_{w}_gap"] = (l <= t) & (h >= a) & (a > -np.inf) & (t != 0)
        F |= {f"{nm}_{k}": v for k, v in G.items()}
    # news reaction: size and direction of 08:30-08:35 against its usual size
    e = (m >= 510) & (m < 515); g = pd.DataFrame({"a": at, "h": h, "l": l, "c": c, "o": o})[e].groupby("a").agg(h=("h", "max"), l=("l", "min"), o=("o", "first"), c=("c", "last")).reindex(range(len(days)))
    big = ((g.h - g.l) > 2 * (g.h - g.l).rolling(20, min_periods=5).median().shift()).to_numpy(); up = (g.c > g.o).to_numpy(); late = (m >= 515) & (m < 1080)
    F["news_spike_up"], F["news_spike_dn"] = late & big[at] & up[at], late & big[at] & ~up[at]
    v = R.rolling(5).mean() / R.rolling(60).mean(); F["calm_week"], F["wild_week"] = (v < .8).shift(fill_value=False).to_numpy()[at], (v > 1.25).shift(fill_value=False).to_numpy()[at]
    if y is not None:
        y = ffill(y); F["smt_low"] = (roll(l, 15, "min") < pd.Series(l).shift(15).rolling(90).min().to_numpy()) & (roll(y, 15, "min") > pd.Series(y).shift(15).rolling(90).min().to_numpy())
    F["mmxm_buy"] = (F["PD_low_swept_1h_back"] | F["asia_low_swept_1h_back"] | F["london_low_swept_1h_back"] | F["PD_low_swept_earlier_back"]) & (F["1h_in_bull_gap"] | F["4h_in_bull_gap"]) & F["5m_structure_up"]
    # one-minute triggers
    one = {"h": h, "l": l, "c": c}; sh, sl = swings(one); a1 = np.maximum(roll(h - l, 60, "mean"), 1e-12); pc = np.r_[np.nan, c[:-1]]
    fresh = roll(l, 30, "min") <= pd.Series(l).shift(30).rolling(90).min().to_numpy()
    psh = np.r_[np.nan, sh[:-1]]; mss = (c > psh) & (pc <= psh); bull = np.r_[False, False, l[2:] > h[:-2]]
    T["mss_after_sweep"] = mss & fresh
    T["unicorn"] = mss & (roll(bull.astype(float), 4, "max") > 0) & fresh
    T["push"] = (c - o > 2.5 * a1) & (c > pd.Series(h).shift().rolling(10).max().to_numpy())
    T["push_down_faded"] = (np.r_[False, (o - c)[:-1] > 2.5 * a1[:-1]]) & (c > o)
    pm = pd.Series(l).shift().rolling(60).min().to_numpy(); T["turtle_soup"] = (l < pm) & (c > pm)
    bg = np.full(n, np.nan); w = np.flatnonzero(np.r_[False, False, h[2:] < l[:-2]]); bg[w] = l[w - 2]; age = idx - ffill(np.where(np.isfinite(bg), idx, np.nan)); bg = ffill(bg)
    T["ifvg_1m"] = (c > bg) & (pc <= np.r_[np.nan, bg[:-1]]) & (age <= 15) & fresh
    b5 = bars(x, 5); j5 = np.searchsorted(b5["end"], end, side="right") - 1; last5 = np.isin(end, b5["end"]); lo5, hi5 = gap_zone(b5, -1); lb, hb = gap_zone(b5, 1)
    was = np.r_[np.nan, hi5[:-1]]; T["ifvg_5m"] = last5 & ((b5["c"] > was)[np.maximum(j5, 0)])
    t5 = hb[np.maximum(j5, 0)]; T["tap_5m_gap"] = (l <= t5) & (np.r_[np.nan, l[:-1]] > t5) & (c > lb[np.maximum(j5, 0)])
    b15 = bars(x, 15); j15 = np.searchsorted(b15["end"], end, side="right") - 1; crt = (b15["l"] < np.r_[np.nan, b15["l"][:-1]]) & (b15["c"] > np.r_[np.nan, b15["l"][:-1]]); T["crt_15m"] = np.isin(end, b15["end"]) & crt[np.maximum(j15, 0)]
    T["bos_5m"] = np.isin(end, b5["end"]) & (np.diff(np.r_[0, structure(b5)]) > 0)[np.maximum(j5, 0)]
    return F, T, adr


def swing_outcomes(x: dict, adr: np.ndarray, cost: float, at: np.ndarray, finance: float, hold: int = 5 * 1380) -> dict:
    """As `outcomes`, held through the night for up to `hold` minute bars; `finance` a year is charged for the time held."""
    o, h, l, t = x["o"], x["h"], x["l"], x["t"]; f, en, res = at + 1, o[at + 1], {}
    for k, (s, g) in SWING.items():
        risk = s * adr[at]; stop, tgt = en - risk, en + g * adr[at]
        out, dur, act = np.full(len(at), np.nan), np.zeros(len(at), int), np.arange(len(at))
        for j in range(hold + 1):
            act = act[f[act] + j < len(o)]; i = f[act] + j                # still open at the end of the data: no result
            lose = l[i] <= stop[act]; win = ~lose & (h[i] > tgt[act]); fin = lose | win | (j == hold)
            q = np.where(lose, np.minimum(stop[act], o[i]), np.where(win, np.maximum(tgt[act], o[i]), o[i]))
            out[act[fin]] = ((q - en[act]) / risk[act])[fin]; dur[act[fin]] = j; act = act[~fin]
            if not len(act):
                break
        days = (t[np.minimum(f + dur, len(o) - 1)] - t[f]) / (1440 * MIN)
        res[k] = (out - (cost + finance * days / 365) * np.abs(en) / risk, dur)
    return res


def outcomes(x: dict, adr: np.ndarray, cost: float, at: np.ndarray, hold: int = 360) -> dict:
    """Net R and minutes held of a long from the open after each minute in `at`. Out at 15:55 or after `hold` minutes."""
    o, h, l, c, m, day = (x[k] for k in ("o", "h", "l", "c", "m", "day"))
    f = at + 1; en = o[f]; left = np.where(m[f] < 955, 955 - m[f], 955 + 1440 - m[f]).clip(max=hold)
    res = {}
    for k, (s, t) in EXITS.items():
        risk = s * adr[at]; stop, tgt = en - risk, en + t * adr[at]
        out, dur, act = np.full(len(at), np.nan), np.zeros(len(at), int), np.arange(len(at))
        for j in range(hold + 1):
            i = np.minimum(f[act] + j, len(o) - 1)
            over = (j >= left[act]) | (day[i] != day[f[act]]) | (f[act] + j >= len(o))
            p = np.where(day[i] != day[f[act]], c[i - 1], o[i])          # the session ended early: last price before the break
            lose = ~over & (l[i] <= stop[act]); win = ~over & ~lose & (h[i] > tgt[act])
            q = np.where(over, p, np.where(lose, np.minimum(stop[act], o[i]), tgt[act])); fin = over | lose | win
            out[act[fin]] = ((q - en[act]) / risk[act])[fin]; dur[act[fin]] = j
            act = act[~fin]
            if not len(act):
                break
        res[k] = (out - cost * np.abs(en) / risk, dur)
    return res


def thin(t: np.ndarray, gap: int = 30) -> np.ndarray:
    """Keep a trigger only if none fired in the `gap` minutes before the last one kept."""
    keep, last = [], -10**9
    for i in t.tolist():
        if i - last >= gap:
            keep.append(i); last = i
    return np.array(keep, int)


def table(df: pd.DataFrame, cost: float, sister: pd.DataFrame | None = None, finance: float | None = None) -> list:
    """For each side: events (trigger, minute, day, results) and their fact matrix. With `finance`, swing exits."""
    out = []
    for side in (1, -1):
        x = arrays(df)
        y = None
        if sister is not None:
            s = sister.reindex(df.index); y = (s["low"] if side > 0 else -s["high"]).to_numpy()
        if side < 0:
            x = mirror(x)
        F, T, adr = facts(x, y); F |= calendar(x)
        ok = np.isfinite(adr) & (np.r_[np.diff(x["t"]), 0] == MIN) & ((x["m"] < 945) | (x["m"] >= 1200)) & (adr > 0)
        names, ev = list(F), []
        for t, v in T.items():
            i = thin(np.flatnonzero(np.asarray(v, bool) & ok)); i = i[i + 1 < len(ok)]
            r = outcomes(x, adr, cost, i) if finance is None else swing_outcomes(x, adr, cost, i, finance)
            ev.append(pd.DataFrame({"trigger": t, "side": side, "i": i, "t": x["t"][i], "day": x["day"][i], "m": x["m"][i], **{k: q[0] for k, q in r.items()}, **{"dur_" + k: q[1] for k, q in r.items()}}))
        ev = pd.concat(ev, ignore_index=True)
        out.append((ev, np.stack([np.asarray(F[k], bool)[ev["i"].to_numpy()] for k in names], axis=1), names))
    return out


def mine(B: np.ndarray, r: np.ndarray, least: int, top: int = 300) -> pd.DataFrame:
    """Best sets of up to three facts by t of the mean of `r` (the t treats trades as independent; use it to rank only)."""
    B = B.astype(np.float32); n_f = B.shape[1]; r = r.astype(np.float32); out = []
    iu = np.triu(np.ones((n_f, n_f), bool))                              # j == k gives pairs, a == j == k single facts
    for a in range(n_f):
        w = B[:, a] > 0
        if w.sum() < least:
            continue
        X, q = B[w][:, a:], r[w]
        n = X.T @ X; s = X.T @ (X * q[:, None]); s2 = X.T @ (X * (q * q)[:, None]); p = X.T @ (X * (q > 0)[:, None])
        with np.errstate(all="ignore"):
            m = s / n; t = np.where((n >= least) & iu[a:, a:], m / np.sqrt(np.maximum(s2 / n - m * m, 1e-9) / n), -np.inf)
        for z in np.argsort(t, axis=None)[-40:]:
            j, k = divmod(int(z), t.shape[1])
            if np.isfinite(t[j, k]):
                out.append((a, a + j, a + k, int(n[j, k]), float(m[j, k]), float(t[j, k]), float(p[j, k] / n[j, k])))
    d = pd.DataFrame(out, columns=["f1", "f2", "f3", "n", "avg", "t", "win"])
    return d.sort_values("t", ascending=False).drop_duplicates(["n", "avg"]).head(top)
