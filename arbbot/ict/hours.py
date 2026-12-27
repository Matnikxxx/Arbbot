"""Time-of-day rules on gold, US100 and forex: in at one New York time, out at another, on days a simple sign allows. [Experimental]

A trading day runs from 18:00 to 17:00 New York. The sign uses days that have ended. Fills are the first price at or after
the half hour (at most five minutes later). Every trade closes before 17:00, so no overnight swap is paid. No stop loss.
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def half_hours(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Price at each half hour (columns: hours, 9.5 is 09:30) and the daily bars, both by trading day."""
    ny = df.index.tz_convert("America/New_York").tz_localize(None)
    m, day = ny.hour * 60 + ny.minute, (ny + pd.Timedelta(hours=6)).normalize()
    k = np.asarray(m % 30 < 5)
    q = pd.DataFrame({"day": day[k], "h": np.asarray(m // 30)[k] / 2, "o": df["open"].to_numpy()[k]}).drop_duplicates(["day", "h"])
    b = df.groupby(day).agg(h=("high", "max"), l=("low", "min"), c=("close", "last"), n=("close", "size"))
    b = b[(b["n"] > 600) & (b.index.weekday < 5)]
    return q.pivot(index="day", columns="h", values="o").reindex(index=b.index, columns=np.arange(48) / 2), b


def sign(b: pd.DataFrame, when: str) -> pd.Series:
    c = b["c"]
    return {"all": pd.Series(True, b.index), "above50": c.shift() > c.rolling(50).mean().shift(), "below50": c.shift() < c.rolling(50).mean().shift(),
            "week_down": c.shift() < c.shift(6)}[when]


def trades(df: pd.DataFrame, c: dict) -> pd.DataFrame:
    p, b = half_hours(df)
    gross = (c["side"] * (p[c["out"]] / p[c["in"]] - 1))[sign(b, c["when"])].dropna()
    return pd.DataFrame({"date": gross.index, "sold": gross.index, "gross": gross.to_numpy()})


def _load(a):
    from pathlib import Path
    from arbbot.ict import histdata
    from arbbot.ict.ifvg import cash_days, dips
    from arbbot.ict.run import _years
    n, c, data = a
    df = histdata.load(c["symbol"], _years(data), Path(data["cache"]), 0, tuple(c["price_range"]))
    return n, trades(df, c), dips(cash_days(df)) if c["symbol"] == "NSXUSD" else {}


def run(cfg: dict):
    from concurrent.futures import ProcessPoolExecutor
    from pathlib import Path
    from arbbot.ict import ifvg
    with ProcessPoolExecutor(3) as ex:
        res = list(ex.map(_load, [(n, c, cfg["data"]) for n, c in cfg["rules"].items()]))
    L = [f"# HOURS\n\n{cfg['label']}\n"]
    for mult in cfg["cost_mult"]:
        T = {n: t.assign(r=t["gross"] - mult * cfg["rules"][n]["cost"]) for n, t, _ in res}
        for *_, d in res:
            T |= d
        L += ["", f"## Costs x{mult}", "", "| Rule | Period | Trades | Win % | Average % | t |", "|---|---|---|---|---|---|"]
        for n, t in T.items():
            for k, (a, b) in cfg["periods"].items():
                r = t.loc[(t["date"] >= a) & (t["date"] <= b), "r"]
                L.append(f"| {n} | {k} | {len(r)} | {100 * (r > 0).mean():.1f} | {100 * r.mean():.3f} | {r.mean() / r.std() * len(r) ** 0.5:.2f} |")
        for n, w in cfg["accounts"].items():
            q = pd.concat([T[x] for x in w])
            L += ["", f"### Account {n}: {w}", ""]
            for k, (a, b) in cfg["periods"].items():
                z = q[(q["date"] >= a) & (q["date"] <= b)]
                L.append(f"- {k}: {ifvg.describe(ifvg.account(T, w, a, b), a, b)}, trades {len(z)}, win {100 * (z['r'] > 0).mean():.1f}%, weeks with a trade {len(set(z['date'].dt.to_period('W')))}")
            r = ifvg.account(T, w, "2012-01-01", "2030-01-01")
            for f, s in (("Y", "2012"), ("M", "2023-01"), ("W", "2026-10-26")) if mult == 1 else ():
                g = (1 + r).groupby(r.index.to_period(f)).prod() - 1
                L += ["", "| Period | Account % | Trades | Win % |", "|---|---|---|---|"]
                L += [f"| {i} | {100 * v:.2f} | {len(z := q[q['sold'].dt.to_period(f) == i])} | {100 * (z['r'] > 0).mean():.0f} |" for i, v in g[g.index >= pd.Period(s, f)].items()]
    out = Path(cfg["out"]); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L + ["", "END OF ROUND"]).replace("np.float64", "") + "\n")
    print("\n".join(L).replace("np.float64", ""))
    return out


def week_trend(p: pd.DataFrame, b: pd.DataFrame, cost: float, finance: float, long_only: bool) -> pd.DataFrame:
    """Textbook trend rule, held from one Monday 09:30 to the next: average sign of the 21, 63 and 252-day change at the
    last close, sized to 1% weekly volatility from the last 60 days. `r` is the return at that size, `raw` unsized."""
    c = b["c"]
    s = (sum(np.sign(c / c.shift(n) - 1) for n in (21, 63, 252)) / 3).shift()
    size = (0.01 / (c.pct_change().rolling(60).std() * 5 ** 0.5)).shift().clip(upper=3)
    first = ~pd.Series(p.index.to_period("W"), p.index).duplicated()
    o = p.loc[first.to_numpy(), 9.5].dropna()
    s, size, d = s.reindex(o.index), size.reindex(o.index), o.index
    if long_only:
        s = s.clip(lower=0)
    held = pd.Series(np.r_[(d[1:] - d[:-1]).days, 0], d)
    raw = np.sign(s) * (o.shift(-1) / o - 1) - cost - finance * held / 365
    t = pd.DataFrame({"date": d, "sold": pd.Series(d, d).shift(-1), "raw": raw, "r": raw * size * s.abs()})
    return t[(s.abs() > 0) & t["r"].notna()].reset_index(drop=True)
