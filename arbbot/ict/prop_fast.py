"""Fast prop-challenge candidates on one-minute forex and index bars (round 7). [Experimental]

night      fade a stretched 15-minute close (|z| of the last 20 closes) in the quiet hours 18:00-01:00 New York;
           target the 20-bar mean at the signal, stop stop_sd standard deviations away, flat by 02:00.
breakout   first one-minute close outside the 19:00-03:00 New York range, 03:00-06:00; stop on the other side, flat 12:00.
overnight  long an index 10 minutes before the cash close, out just after the next open; stop one ATR(14).
swing      arbbot.ict.prop_swing on daily forex bars (decision 16:40 New York).

Timing: signals use closed bars, fills are the next one-minute open, the stop is checked before the target in every
bar, the fill bar included. Costs: half the spread of the fill minute and of the exit minute, one more spread on stops,
financing per 17:00 New York crossing. HistData has no ask, so forex spreads there are the FXCM medians for the same
New York half hour (configs/ict/fx_spreads.json).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from arbbot.ict import prop_swing as ps

MIN = 60_000_000_000


def light(df: pd.DataFrame, session=(0, 1010), tz="America/New_York") -> dict:
    ny = df.index.tz_convert(tz)
    loc = ny.tz_localize(None).as_unit("ns").asi8
    m = loc // MIN % 1440
    days = loc // (1440 * MIN)
    u, inv = np.unique(days, return_inverse=True)
    x = {k[0]: df[k].to_numpy(float) for k in ("open", "high", "low", "close")}
    nan = np.full(len(df), np.nan)
    return {**x, "spread": df["spread"].to_numpy(float), "t": df.index.as_unit("ns").asi8, "ny": ny, "min": m, "session": session,
            "date": np.array([d.date() for d in pd.to_datetime(u * 1440 * MIN)], dtype=object)[inv],
            "mm": (m - 1020) % 1440, "night": (loc + 420 * MIN) // (1440 * MIN), "sh": nan, "sl": nan, "trend": nan}


def _exit(x, side, a, end, stop, tgt):
    """Bars a..end-1; time exit at the open of bar end."""
    h, l = (x["h"][a:end], x["l"][a:end]) if side == 1 else (-x["l"][a:end], -x["h"][a:end])
    s, t = side * stop, side * tgt if tgt is not None else np.inf
    i, j = np.flatnonzero(l <= s), np.flatnonzero(h >= t)
    i, j = (i[0] if len(i) else 1 << 40), (j[0] if len(j) else 1 << 40)
    if i <= j and i < 1 << 40:
        return a + i, side * min(s, side * x["o"][a + i]), "stop"
    if j < 1 << 40:
        return a + j, tgt, "target"
    return end, x["o"][end], "time"


def _row(x, side, a, stop, tgt, end, costs):
    entry, risk = x["o"][a], abs(x["o"][a] - stop)
    e, px, why = _exit(x, side, a, end, stop, tgt)
    sp = x["spread"]
    cost = (sp[a] + sp[e]) / 2 + (costs["slip_mult"] * sp[e] if why == "stop" else 0)
    nights = round((x["night"][e] - x["night"][a]))
    cost += nights / 365 * costs.get("finance_long" if side == 1 else "finance_short", 0) * entry
    g = side * (px - entry) / risk
    return {"date": x["date"][a], "dir": side, "a": a, "e": e, "fill_time": x["ny"][a], "exit_time": x["ny"][e], "entry": entry,
            "exit": px, "risk": risk, "reason": why, "gross_r": g, "net_r": g - cost / risk}


COLS = ["date", "dir", "a", "e", "fill_time", "exit_time", "entry", "exit", "risk", "reason", "gross_r", "net_r"]


def _window_end(x, a, mm_end):
    """First bar of the same night at or after mm_end, or the night's last bar."""
    n = len(x["mm"])
    q = min(n, a + 1440)
    hit = np.flatnonzero((x["mm"][a:q] >= mm_end) | (x["night"][a:q] != x["night"][a]))
    if not len(hit):
        return n - 1
    e = a + hit[0]
    return e if x["night"][e] == x["night"][a] else e - 1


def night(x, c, costs):
    k = x["t"] // (c.get("tf", 15) * MIN)
    e15 = np.flatnonzero(np.r_[k[1:] != k[:-1], False])       # last minute of each finished bar (15 minutes by default)
    s = pd.Series(x["c"][e15])
    mean, sd = s.rolling(20).mean().to_numpy(), s.rolling(20).std().to_numpy()
    with np.errstate(invalid="ignore", divide="ignore"):
        z = (s.to_numpy() - mean) / sd
    f = e15 + 1
    ok = (np.abs(z) > c["z"]) & (x["mm"][f] >= c.get("from_mm", 60)) & (x["mm"][f] < 480) & (x["t"][f] - x["t"][e15] <= 5 * MIN)
    rows, free = [], -1
    for i in np.flatnonzero(ok):
        a = f[i]
        if a <= free:
            continue
        side = -1 if z[i] > 0 else 1
        if side * (mean[i] - x["o"][a]) < c["min_edge"] * x["spread"][a]:   # the way back to the mean must pay the spread
            continue
        end = _window_end(x, a, 540)
        if end <= a:
            continue
        rows.append(_row(x, side, a, x["o"][a] - side * c["stop_sd"] * sd[i], mean[i], end, costs))
        free = rows[-1]["e"]
    return pd.DataFrame(rows, columns=COLS)


def breakout(x, c, costs):
    cut = np.flatnonzero(np.diff(x["night"])) + 1
    rows = []
    for p, q in zip(np.r_[0, cut], np.r_[cut, len(x["mm"])]):
        mm = x["mm"][p:q]
        r0, r1, r2 = p + np.searchsorted(mm, [120, 600, 780])
        if r1 - r0 < 400 or r2 <= r1:
            continue
        hi, lo = x["h"][r0:r1].max(), x["l"][r0:r1].min()
        hit = np.flatnonzero((x["c"][r1:r2] > hi) | (x["c"][r1:r2] < lo))
        if not len(hit) or r1 + hit[0] + 1 >= q:
            continue
        a = r1 + hit[0] + 1
        side = 1 if x["c"][a - 1] > hi else -1
        stop = lo if side == 1 else hi
        end = _window_end(x, a, 1140)
        if end > a and side * (x["o"][a] - stop) > 0:
            rows.append(_row(x, side, a, stop, x["o"][a] + side * c["tp"] * abs(x["o"][a] - stop) if c.get("tp") else None, end, costs))
    return pd.DataFrame(rows, columns=COLS)


def overnight(x, c, costs):
    d = ps.day_bars(x)
    f = ps._features(d)
    up, down = f["bias"].to_numpy(), (d["c"] < d["c"].shift()).to_numpy()
    s0, rows = x["session"][0], []
    for i in range(200, len(d)):
        if (c["when"] != "all" and not up[i]) or (c["when"] == "dip" and not down[i]):
            continue
        a = d["k"].iat[i] + 1
        later = np.flatnonzero((x["night"][a:a + 9000] > x["night"][a]) & (x["min"][a:a + 9000] >= s0 + 1) & (x["min"][a:a + 9000] < s0 + 60))
        if len(later):
            rows.append(_row(x, 1, a, x["o"][a] - f["atr"].iat[i], None, a + later[0], costs))
    return pd.DataFrame(rows, columns=COLS)


def swing(x, c, costs):
    return ps.swing(x, c, costs)


def fastdip(x, c, costs):
    """The card 23 dip rule on tf-minute bars of the cash session; the trend average still spans 200 sessions."""
    n = (x["session"][1] - x["session"][0]) // c["tf"]
    return ps.swing({**x, "bar_min": c["tf"]}, {**c, "trend_bars": 200 * n}, costs)


def spreads(cfg: dict):
    """Median FXCM spread per pair and New York half hour (an aggregate; no prices are stored)."""
    import json
    from pathlib import Path
    from arbbot.ict import fxcm
    out = {}
    for m in cfg["data"]["symbols"]:
        df = fxcm.load(m["symbol"], cfg["data"]["start"], cfg["data"]["end"], Path("data/ict/fxcm"), tuple(m["price_range"]))
        ny = df.index.tz_convert("America/New_York")
        g = df["spread"].groupby((ny.hour * 60 + ny.minute) // 30)
        out[m["symbol"]] = [round(float(v), 7) for v in g.median().reindex(range(48)).ffill().bfill()]
        print("SPREADS", m["symbol"], len(df), json.dumps(out[m["symbol"]]))
    p = Path("results/ict/fx-spreads"); p.mkdir(parents=True, exist_ok=True)
    (p / "report.md").write_text(json.dumps(out) + "\n")
    return p


def _market(args):
    m, cfg = args
    import json
    from pathlib import Path
    from arbbot.ict import fxcm, histdata
    from arbbot.ict.run import _years
    dc = cfg["data"]
    if dc["source"] == "fxcm":
        df = fxcm.load(m["symbol"], dc["start"], dc["end"], Path("data/ict/fxcm"), tuple(m["price_range"]))
    else:
        df = histdata.load(m["symbol"], _years(dc), Path(dc["cache"]), m.get("assumed_spread", 0), tuple(m["price_range"]))
    x = light(df, tuple(m["session"]))
    if m["group"] == "fx" and dc["source"] == "histdata":
        x["spread"] = np.array(json.loads(Path(cfg["fx_spreads"]).read_text())[m["symbol"]])[x["min"] // 30]
    x["spread"] = x["spread"] + m.get("commission", 0) * x["c"]      # round trip commission as a share of the price
    out = {}
    for c in cfg["components"]:
        if c["group"] == m["group"]:
            j = globals()[c["model"]](x, c, {**cfg["costs"], **m["finance"]}).assign(market=m["symbol"])
            out[c["name"]] = (j, ps.mark(j, x))
    return m["symbol"], out, (str(df.index[0])[:10], str(df.index[-1])[:10], len(df))


def run(cfg: dict):
    """Pick at most one component per family on dev, combine at equal risk, pick the risk on dev, read the test once."""
    from concurrent.futures import ProcessPoolExecutor
    from pathlib import Path
    st, per = ps.pm.st, cfg["periods"]
    cut = lambda q, k: q[(pd.to_datetime(q["date"]) >= per[k][0]) & (pd.to_datetime(q["date"]) <= per[k][1])]
    with ProcessPoolExecutor(3) as ex:
        res = list(ex.map(_market, [(m, cfg) for m in cfg["data"]["symbols"]]))
    names = [c["name"] for c in cfg["components"]]
    J = {n: pd.concat([o[n][0] for _, o, _ in res if n in o]) for n in names}
    D = {n: pd.concat([o[n][1] for _, o, _ in res if n in o]).groupby(level=0).sum() for n in names}
    L = [f"# {cfg['title']}\n\n{cfg['label']}\n", "| Market | First | Last | Bars |", "|---|---|---|---|"] + [f"| {s} | {i[0]} | {i[1]} | {i[2]} |" for s, _, i in res]
    first = next(iter(per))
    if cfg.get("frozen_use"):
        use, risk = cfg["frozen_use"], cfg["frozen_risk"]
    else:
        L += ["", "| Component | Dev stats | Markets positive |", "|---|---|---|"]
        best = {}
        for c in cfg["components"]:
            q = cut(J[c["name"]], "dev"); s = st(q); g = q.groupby("market")["net_r"].sum()
            L.append(f"| {c['name']} | {s} | {(g > 0).sum()}/{len(g)} |")
            if s.get("net", -9) > 0 and s["t"] >= cfg["min_t"] and (g > 0).mean() > 0.5 and s["t"] > best.get(c["family"], (0, ""))[0]:
                best[c["family"]] = (s["t"], c["name"])
        use, risk = [b[1] for b in best.values()], None
    L += ["", f"Portfolio: {use}"]
    if use:
        d, j = pd.concat([D[n] for n in use]).groupby(level=0).sum(), pd.concat([J[n] for n in use])
        for k in per:
            v = d["pnl"].reindex(pd.bdate_range(*per[k])).fillna(0); q = cut(j, k)
            L.append(f"\n{k}: {st(q)}; Sharpe {v.mean() / v.std() * 252 ** 0.5:.2f}; weeks with a trade {100 * (q['fill_time'].dt.strftime('%G-%V').nunique()) / (len(v) / 5):.0f}%")
        L += ["", "| Component | Market | Period | Stats |", "|---|---|---|---|"]
        L += [f"| {n} | {s} | {k} | {st(cut(o[n][0], k))} |" for n in use for s, o, _ in res if n in o for k in per]
        q = j.assign(y=pd.to_datetime(j["date"]).dt.year).groupby("y")["net_r"].agg(["count", "sum"])
        L += ["", "| Year | Trades | Total R |", "|---|---|---|"] + [f"| {y} | {int(r['count'])} | {r['sum']:.1f} |" for y, r in q.iterrows()]
        L += ["", "| Rules | Risk % | Period | Pass 1m | Pass 3m | Pass 6m | Fail 6m | Pass 12m | Pass ever | Fail ever | Median days | No edge, 6m | No edge, ever |", "|" + "---|" * 13]
        for r in cfg["prop"]["rule_sets"]:
            dev = {rk: ps.challenge(d, r, rk, *per[first], horizon=183)["pass"] for rk in cfg["prop"]["risk_pct"]} if risk is None else None
            for rk in ([max(dev, key=dev.get)] if dev else [risk[r["name"]]]):
                for k in per:
                    w = d.loc[per[k][0]:per[k][1]]; z = w.assign(pnl=w["pnl"] - w["pnl"].mean())
                    h = {n: ps.challenge(w, r, rk, horizon=n) for n in (30, 91, 183, 365, None)}
                    L.append(f"| {r['name']} | {rk} | {k} | " + " | ".join(str(v) for v in (h[30]["pass"], h[91]["pass"], h[183]["pass"], round(h[183]["daily"] + h[183]["max"], 1),
                             h[365]["pass"], h[None]["pass"], round(h[None]["daily"] + h[None]["max"], 1), h[None]["median_calendar_days"],
                             ps.challenge(z, r, rk, horizon=183)["pass"], ps.challenge(z, r, rk)["pass"])) + " |")
    out = Path(cfg["out"]); out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text("\n".join(L + ["", "END OF ROUND"]) + "\n")
    print("\n".join(L))
    return out
