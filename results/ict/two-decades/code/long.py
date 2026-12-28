"""Rules on US100, US500, US30 and gold that must work before 2011 and in 2011-2021; 2022-2026 is read last. [Experimental]

Runs in GitHub Actions on Yahoo daily bars; prints results, no prices. Buying index dips is left out: that is card 37.
"""
import itertools
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from numba import njit

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "index-low-close" / "code"))
import daily as Y

EXITS = list(itertools.product((1.5, 2.0, 3.0), (5, 10), (0.0, 0.25, 0.5, -1.0)))   # stop, days, profit needed; -1: first better close
ENTRIES = (0.0, 0.25, 0.5, 0.75)
CUT = [np.datetime64("2011-01-01"), np.datetime64("2022-01-01"), np.datetime64("2026-11-14")]


@njit
def engine(o, h, l, c, a, day, sg, limit, stop, N, far, cost, fin):
    R, S, E = [0.0][:0], [0][:0], [0][:0]
    busy = -1
    for i in range(210, len(c) - N):
        if not sg[i] or i < busy or not a[i] > 0:
            continue
        en, j = c[i], i
        if limit > 0:
            j, lim = i + 1, c[i] - limit * a[i]
            if not l[j] < lim:
                continue
            en = min(lim, o[j])
        sl = en - stop * a[i]
        k, px = i, 0.0
        while True:
            k += 1
            if l[k] <= sl:
                px = sl if k == j else min(sl, o[k])
                break
            if k == i + N or (far < 0 and c[k] > c[k - 1]) or (far >= 0 and c[k] > en + 2 * cost * abs(en) + far * a[i]):
                px = c[k]
                break
        R.append((px - en - abs(en) * (cost + fin * (day[k] - day[j]) / 365)) / (stop * a[i]))
        S.append(i)
        E.append(k)
        busy = k
    return np.array(R), np.array(S), np.array(E)


def signals(d):
    c, r, rng = d["c"], d["c"].diff(), d["h"] - d["l"]
    u, v = r.clip(lower=0).ewm(alpha=0.5).mean(), (-r).clip(lower=0).ewm(alpha=0.5).mean()
    rsi, ibs, m, s, a = 100 * u / (u + v), (c - d["l"]) / rng, c.rolling(20).mean(), c.rolling(20).std(), rng.rolling(14).mean()
    dn = r < 0
    two = dn & dn.shift(fill_value=False)
    B = {"rsi<5": rsi < 5, "rsi<10": rsi < 10, "rsi<20": rsi < 20, "ibs<.1": ibs < 0.1, "ibs<.2": ibs < 0.2, "2down": two, "3down": two & dn.shift(2, fill_value=False),
         "10low": c <= c.rolling(10).min(), "20low": c <= c.rolling(20).min(), "band1.5": c < m - 1.5 * s, "band2": c < m - 2 * s, "drop.75": r < -0.75 * a, "drop1": r < -a}
    n = sum(B[k].astype(int) for k in ("rsi<10", "ibs<.2", "3down", "10low", "band1.5", "drop.75"))
    return B | {f"vote{k}": n >= k for k in (2, 3, 4)}


def stat(r):
    w = r > 0
    if len(r) < 5 or w.all() or not w.any():
        return len(r), np.nan, np.nan, np.nan, np.nan
    return len(r), 100 * w.mean(), r.mean(), r.mean() / r.std() * len(r) ** 0.5, -r[~w].mean() / r[w].mean()


if __name__ == "__main__":
    D, out = {n: Y.yahoo(s) for n, s in (("US500", "^GSPC"), ("US100", "^NDX"), ("US30", "^DJI"), ("gold", "GC=F"), ("silver", "SI=F"))}, []
    for n, d in D.items():
        print(n, len(d), "days from", d.index[0].date())
        for side in (1, -1):
            z = d if side > 0 else Y.mirror(d)
            sg = {"dip " + k: v for k, v in signals(z).items()} | {"up " + k: v for k, v in signals(Y.mirror(z)).items()}
            if side > 0 and n.startswith("US"):
                sg = {k: v for k, v in sg.items() if k.startswith("up")}
            c, rng = z["c"], z["h"] - z["l"]
            F = {"any": c == c, "t200": c > c.rolling(200).mean(), "against200": c < c.rolling(200).mean(), "calm": rng.rolling(5).mean() < rng.rolling(60).mean()}
            o, h, l, cc = (z[k].to_numpy(float) for k in "ohlc")
            a, day = rng.rolling(14).mean().to_numpy(), (z.index - z.index[0]).days.to_numpy()
            for (sn, s), (fn, f), roll in itertools.product(sg.items(), F.items(), (0, 61, 137)):
                x = np.roll((s & f).to_numpy(bool), roll)
                for lim, (stop, N, far) in itertools.product(ENTRIES, EXITS):
                    r, i, e = engine(o, h, l, cc, a, day, x, lim, stop, N, far, 5e-4 if n == "silver" else 2e-4, 0.06)
                    t = z.index.to_numpy()[e] if len(e) else np.array([], "datetime64[ns]")
                    p = [stat(r[(t >= lo) & (t < hi)]) for lo, hi in zip([np.datetime64("1900-01-01"), *CUT[:2]], CUT)]
                    if p[0][0] >= 30 and p[1][0] >= 30:
                        out.append((roll, n, side, sn, fn, lim, stop, N, far, *p[0], *p[1], *p[2]))
    A = pd.DataFrame(out, columns="roll market side sig f limit stop N far".split() + [a + b for b in "012" for a in ("n", "win", "avg", "t", "loss")])
    pd.set_option("display.width", 260)
    for w, l in ((85, 2.5), (80, 2.5), (75, 2.2), (70, 1.6), (65, 1.2)):
        for roll in (0, 61, 137):
            a = A[A["roll"] == roll]
            q = a[(a.win0 >= w) & (a.win1 >= w) & (a.loss0 <= l) & (a.loss1 <= l) & (a.avg0 > 0) & (a.avg1 > 0)]
            print("REAL" if not roll else "SHUFFLED", len(a), f"{w}%+ loss<={l} in both:", len(q), "then win", round(q.win2.mean(), 1), "loss", round(q.loss2.mean(), 2), "avg", round(q.avg2.mean(), 3),
                  "gained", round((q.avg2 > 0).mean(), 2), q.market.value_counts().to_dict())
    a = A[A["roll"] == 0]
    q = a[(a.win0 >= 65) & (a.win1 >= 65) & (a.t0 > 1.5) & (a.t1 > 1.5)]
    print(len(q), "with t above 1.5 in both and 65%+ wins; then gained", round((q.avg2 > 0).mean(), 2), q.groupby(["market", "side", "sig"]).agg(k=("n0", "size"), win0=("win0", "mean"), win1=("win1", "mean"), win2=("win2", "mean"), loss1=("loss1", "mean"), avg0=("avg0", "mean"), avg1=("avg1", "mean"), avg2=("avg2", "mean")).sort_values("k", ascending=False).round(2).head(20).to_string(), sep="\n")
    print(q.assign(s=q.t0 + q.t1).sort_values("s", ascending=False).drop(columns=["roll", "s"]).head(25).round(2).to_string(index=False))
