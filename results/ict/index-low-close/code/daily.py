"""Daily-bar test of index rules on Yahoo's cash indexes (US500 ^GSPC, US100 ^NDX, US30 ^DJI). [Experimental]

Usage: python results/ict/index-low-close/code/daily.py            (GitHub Actions; prints results only, no prices)
Daily bars miss the night, so a limit fills only when the cash session trades through it. A stop is counted before a target.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from arbbot.ict import forward_set as F

COST, FIN = 2e-4, 0.06
SPLIT = pd.Timestamp("2010-11-14")                                      # the research read HistData from here on


def band(d, k=2.0):
    c = d["c"]
    return (c < c.rolling(20).mean() - k * c.rolling(20).std()).to_numpy()


def run(d, sig, limit, stop, days, exit_, target=None, every=False, cost=COST, far=0.0):
    """Buys only (mirror the bars for sells). exit_: 'profit' first close in profit by `far` average ranges, 'up' first close above the day before."""
    o, h, l, c = (d[k].to_numpy(float) for k in "ohlc")
    a, t = (d["h"] - d["l"]).rolling(14).mean().to_numpy(), d.index
    busy, out = -1, []
    for i in np.flatnonzero(sig):
        if i < 210 or i + days >= len(c) or (not every and i < busy) or not a[i] > 0:
            continue
        en, j = c[i], i
        if limit:
            j = i + 1
            lim = c[i] - limit * a[i]
            if not l[j] < lim:
                continue
            en = min(lim, o[j])
        sl, tp = en - stop * a[i], en + target * a[i] if target else np.inf
        for k in range(i + 1, i + days + 1):
            new = k == j                                                # filled during this bar
            if l[k] <= sl:
                px = sl if new else min(sl, o[k])
                break
            if h[k] > tp and not new:
                px = max(tp, o[k])
                break
            if k == i + days or (exit_ == "profit" and c[k] > en + 2 * cost * abs(en) + far * a[i]) or (exit_ == "up" and c[k] > c[k - 1]):
                px = c[k]
                break
        out.append((t[i], t[k], (px - en - abs(en) * (cost + FIN * (t[k] - t[j]).days / 365)) / (stop * a[i])))
        busy = k
    return pd.DataFrame(out, columns=["sig", "sell", "R"])


BAND = dict(limit=0.25, stop=4.0, days=10, exit_="profit")              # the 90% candidate, not chosen by the user
CARD44 = dict(limit=0.5, stop=0.75, days=10, exit_=None, target=1.5)     # 1:2
CARD46 = dict(limit=0.5, stop=3.0, days=8, exit_="profit", far=0.5)     # results/ict/index-band-far
CARD50 = dict(limit=0.25, stop=1.5, days=10, exit_="profit", far=0.25)   # results/ict/index-low-close-70
CARD37 = dict(limit=0.5, stop=2.5, days=5, exit_="up")
CARD40 = dict(limit=None, stop=1.5, days=8, exit_=None, target=0.75)


def mirror(d):
    return pd.DataFrame({"o": -d["o"], "h": -d["l"], "l": -d["h"], "c": -d["c"]})


def rules(d):
    return {"50": lambda **k: run(d, ((d["c"] - d["l"]) / (d["h"] - d["l"]) < 0.1).to_numpy(), **{**CARD50, **k}),
            "46": lambda **k: run(d, band(d), **{**CARD46, **k}),
            "band": lambda **k: run(d, band(d), **{**BAND, **k}),
            "44": lambda **k: run(d, ((d["c"] - d["l"]) / (d["h"] - d["l"]) < 0.1).to_numpy(), **{**CARD44, **k}),
            "37": lambda **k: run(d, F.signal(37, d, 1)[0], **{**CARD37, **k}),
            "40": lambda **k: pd.concat([run(d, F.signal(40, d, 1)[0], **{**CARD40, **k}), run(mirror(d), F.signal(40, d, -1)[0], **{**CARD40, **k})])}


def line(label, x):
    r = x["R"].to_numpy()
    if len(r) < 3:
        print(f"{label:34s} n {len(r)}")
        return
    m = x.groupby(x["sell"].dt.to_period("M"))["R"].sum()               # month sums: trades in several indexes overlap
    y = x.groupby(x["sell"].dt.year)["R"].sum()
    w = r > 0
    print(f"{label:34s} n {len(r):4d} win {100 * w.mean():5.1f} avg {r.mean():+.3f} t {m.sum() / (m ** 2).sum() ** .5:+.2f} "
          f"loss {-r[~w].mean() / r[w].mean() if (~w).any() else 0:4.1f} wins, years up {(y > 0).sum()}/{len(y)}, worst {r.min():.2f}")


def yahoo(sym):
    d = F.yahoo(sym, "1d", "max").rename(columns=dict(open="o", high="h", low="l", close="c"))
    d.index = d.index.normalize()
    d = d[~d.index.duplicated() & (d["l"] > 0)]
    if d.index.to_series().diff().median() > pd.Timedelta("2D"):
        raise RuntimeError(f"{sym}: not daily bars")
    ok = (d["h"] > d["l"]) & (d["h"] >= d["c"]) & (d["l"] <= d["c"])
    bad = (~ok).rolling(250).mean()
    first = bad[bad > 0.02].index.max() if (bad > 0.02).any() else d.index[0]   # old rows without a real high and low
    d = d[d.index > first]
    d = d[(d["h"] > d["l"])]
    d["o"] = d["o"].clip(d["l"], d["h"])
    return d


def compare(label, D, names, card, base, keep, seed=46):
    """One line for the rule and one for any day with the same order and exits."""
    x = keep(pd.concat([rules(D[n])[card]() for n in names]))
    line(label, x)
    rng, E = np.random.default_rng(seed), {n: keep(run(D[n], np.ones(len(D[n]), bool), every=True, **base)) for n in names}
    s = np.concatenate([rng.choice(E[n]["R"].to_numpy(), (20000, len(keep(rules(D[n])[card]())))) for n in names], 1)
    print(f"    any day: win {100 * (s > 0).mean():.1f} avg {s.mean():+.3f}; random sets as good: avg {(s.mean(1) >= x['R'].mean()).mean():.4f} win {((s > 0).mean(1) >= (x['R'] > 0).mean()).mean():.4f}")


if __name__ == "__main__":
    D = {n: yahoo(s) for n, s in (("US500", "^GSPC"), ("US100", "^NDX"), ("US30", "^DJI"))}
    for n, d in D.items():
        print(n, "days", len(d), d.index[0].date(), "to", d.index[-1].date(), "| open equals the last close:", round(float((d["o"] == d["c"].shift()).mean()), 2),
              "| mean range %", (100 * (d["h"] - d["l"]) / d["c"]).groupby(d.index.year // 5 * 5).mean().round(2).to_dict())
    old = lambda x: x[x["sell"] < SPLIT]
    new = lambda x: x[(x["sig"] >= pd.Timestamp("2011-09-15")) & (x["sell"] < "2026-11-14")]
    rng = np.random.default_rng(44)
    for card, names in (("44", ["US100", "US500"]), ("band", list(D)), ("37", ["US100", "US500"]), ("40", ["US100"])):
        X = {n: rules(D[n])[card]() for n in D}
        P = pd.concat([X[n] for n in names])
        print(f"\n##### card {card} on {names}")
        line("known years 2011-2026", new(P))
        line("UNREAD before 2010-11-14", old(P))
        for n in D:
            line(f"  {n} old", old(X[n]))
        for a, b in ((1900, 1992), (1993, 2000), (2001, 2010)):
            line(f"  {a}-{b}", old(P)[old(P)["sell"].dt.year.between(a, b)])
        line("  cost x3 old", old(pd.concat([rules(D[n])[card](cost=6e-4) for n in names])))
        if card == "40":
            continue
        base = {"44": CARD44, "band": BAND, "37": CARD37}[card]
        E = {n: old(run(D[n], np.ones(len(D[n]), bool), every=True, **base)) for n in names}
        s = np.concatenate([rng.choice(E[n]["R"].to_numpy(), (20000, len(old(X[n])))) for n in names], 1)
        v = old(P)["R"]
        print(f"  any day, same order and exit: win {100 * (s > 0).mean():.1f} avg {s.mean():+.3f}; random sets as good: avg {(s.mean(1) >= v.mean()).mean():.4f} win {((s > 0).mean(1) >= (v > 0).mean()).mean():.4f}")
        print("  by year", old(P).groupby(old(P)["sell"].dt.year)["R"].agg(["count", "sum"]).round(1).T.to_dict("list"))
    # unread too: this market was never read by the minute searches
    for card in ("44", "band"):
        line(f"card {card} on US30, 2011-2026", new(rules(D["US30"])[card]()))
