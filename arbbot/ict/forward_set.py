"""Forward test of cards 37, 39, 40, 50 and 371 (card 37 with a fixed target) on prices after 2026-11-13. [Experimental] Simulation only: no orders.

  python -m arbbot.ict.forward_set signals > trades.csv     (GitHub Actions; Yahoo Finance bars, no key)
  python -m arbbot.ict.forward_set book trades.csv          (local; updates forward/set/ledger.csv)

The rules are the cards' rules and are frozen. tests/ict/test_ict.py checks the engine for look-ahead and on random prices;
on HistData minutes it reproduces the cards' own trade lists (forward/README.md).

Prices: index days are Yahoo's cash index (^NDX, ^GSPC). Index fills use the front future (NQ=F, ES=F), scaled to the cash index
at each day's close, because the backtest used CFDs that follow the cash index. Forex uses Yahoo's five-minute bars; hourly
bars are used only for the older days of the averages. Costs are assumed, as in the cards.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

START = "2026-11-16"                    # first session after the last price used to choose the rules
LEDGER = Path("forward/set/ledger.csv")
BALANCE, RISK = 1000.0, 0.02
KEY = ["card", "market", "side", "signal_day"]
INDEX = {"US100": ("^NDX", "NQ=F"), "US500": ("^GSPC", "ES=F")}
FOREX = {"AUDCAD": "AUDCAD=X", "NZDCAD": "NZDCAD=X", "EURGBP": "EURGBP=X"}
RULES = {
    37: dict(markets=["US100", "US500"], sides=[1], limit=0.5, stop=2.5, target=None, days=5, fin=0.06),
    39: dict(markets=list(FOREX), sides=[1, -1], limit=0.5, stop=1.5, target=None, days=10, fin=0.02),
    40: dict(markets=["US100"], sides=[1, -1], limit=None, stop=1.5, target=0.75, days=8, fin=0.06),
    50: dict(markets=["US100", "US500"], sides=[1], limit=0.25, stop=1.5, target=None, days=10, fin=0.06),
    371: dict(markets=["US100", "US500"], sides=[1], limit=0.5, stop=2.5, target=1.0, days=10**6, fin=0.06),   # card 37's signal, no day limit
}
OWN = [50, 371]                         # joined later, each with its own $1,000, so the balance of the first three stays as booked
COST = 2e-4


def sessions(q: pd.DataFrame, forex: bool, step: int = 1) -> pd.DataFrame:
    """Daily high, low, close from bars of `step` minutes in New York time. Index 09:30-16:00; forex 20:00-16:40."""
    m = q.index.hour * 60 + q.index.minute
    if forex:
        x = q[(m >= 1200) | (m < 1000)]
        k = (x.index + pd.Timedelta("6h")).normalize()
    else:
        x = q[(m >= 570) & (m < 960)]
        k = x.index.normalize()
    d = x.groupby(k).agg(h=("high", "max"), l=("low", "min"), c=("close", "last"), n=("close", "size"))
    return d[(d["n"] * step > (600 if forex else 200)) & (d.index.weekday < 5)][["h", "l", "c"]]


def signal(card: int, d: pd.DataFrame, side: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(signal, average range, close) per day, on mirrored prices for sells."""
    c = d["c"] * side
    hi, lo = (d["h"], d["l"]) if side > 0 else (-d["l"], -d["h"])
    r, a, sma, sd = c.diff(), (hi - lo).rolling(14).mean(), c.rolling(20).mean(), c.rolling(20).std()
    if card == 40:
        up = r > 0
        n = ((c >= c.rolling(20).max()) * 1 + ((c - lo) / (hi - lo) > 0.8) + (up & up.shift(fill_value=False) & up.shift(2, fill_value=False))
             + (r > 0.75 * a) + (c > sma + 1.5 * sd) + (c > hi.rolling(5).max().shift()))
        s = (n >= 4) & (c > c.rolling(200).mean()) & (c.rolling(50).mean() > c.rolling(200).mean())
    elif card == 50:
        s = (c - lo) / (hi - lo) < 0.1
    else:
        dn = r < 0
        u, v = r.clip(lower=0).ewm(alpha=0.5).mean(), (-r).clip(lower=0).ewm(alpha=0.5).mean()
        n = ((100 * u / (u + v) < 10) * 1 + ((c - lo) / (hi - lo) < 0.2) + (dn & dn.shift(fill_value=False) & dn.shift(2, fill_value=False))
             + (c <= c.rolling(10).min()) + (c < sma - 1.5 * sd) + (r < -0.75 * a))
        s = (n >= 3) & ((c < c.rolling(200).mean()) if card == 39 else True)
    return s.to_numpy(bool), a.to_numpy(), c.to_numpy()


def trades(card: int, market: str, q: pd.DataFrame, d: pd.DataFrame) -> pd.DataFrame:
    """Every trade of one card in one market. q: bars in New York time; d: finished sessions only."""
    rule, out = RULES[card], []
    fx = market in FOREX
    m = np.asarray(q.index.hour * 60 + q.index.minute)
    # five-minute bars have no 16:39 bar, so the 16:40 bar is kept for its open: the exit price, never a fill
    q = q[(m >= 1200) | (m < (1001 if (m % 5 == 0).all() else 1000))] if fx else q
    m = np.asarray(q.index.hour * 60 + q.index.minute)
    live, ix = (m < 1000) | (m >= 1200), q.index.to_numpy()
    out_at = pd.Timedelta("16h39min") if fx else pd.Timedelta("16h5min")
    pos = lambda t: int(np.searchsorted(ix, np.datetime64(t)))
    for side in rule["sides"]:
        s, atr, c = signal(card, d, side)
        o, h, l = (q[k].to_numpy(float) for k in ("open", "high", "low")) if side > 0 else (-q[k].to_numpy(float) for k in ("open", "low", "high"))
        busy = np.datetime64("1970")
        for i in range(210, len(d)):
            if not s[i]:
                continue
            nxt = d.index[i + 1] if i + 1 < len(d) else d.index[i] + pd.offsets.BDay(1)   # shortcut: ignores holidays for the newest day only
            a = pos(nxt - pd.Timedelta("4h")) if fx else pos(d.index[i] + out_at)
            row = dict(card=card, market=market, side="buy" if side > 0 else "sell", signal_day=d.index[i].date())
            if rule["limit"]:
                z, lim = pos(nxt + out_at), c[i] - rule["limit"] * atr[i]
                f = np.flatnonzero(live[a:z] & (l[a:z] < lim))
                if not len(f):
                    if z >= len(ix) and (not len(ix) or ix[-1] > busy):
                        out.append(row | dict(status="order waiting", entry=side * lim, stop=side * (lim - rule["stop"] * atr[i])))
                    continue
                b = a + f[0]
                en = min(lim, o[b])
            elif a < len(ix):
                b, en = a, o[a]
            else:
                out.append(row | dict(status="order waiting"))
                continue
            if ix[b] <= busy:
                continue
            risk = rule["stop"] * atr[i]
            sl, tp = en - risk, en + rule["target"] * atr[i] if rule["target"] else np.inf
            last = i + rule["days"]
            done = lambda k: k == last or (card == 37 and c[k] > c[k - 1]) or (card == 39 and c[k] > en + 2 * COST * abs(en)) \
                or (card == 50 and c[k] > en + 2 * COST * abs(en) + 0.25 * atr[i])
            k = next((k for k in range(i + 1, min(last, len(d) - 1) + 1) if done(k)), None)
            x = min(pos(d.index[k] + out_at), len(ix)) if k is not None else len(ix)
            hit = np.flatnonzero(live[b:x] & ((l[b:x] <= sl) | (h[b:x] > tp) & ((np.arange(b, x) > b) | (not rule["limit"]))))
            if len(hit):
                e = b + hit[0]
                stop = l[e] <= sl
                px = (sl if stop else tp) if e == b else min(sl, o[e]) if stop else max(tp, o[e])
                status = "stopped" if stop else "target"
            elif x < len(ix):
                e, px, status = x, o[x], "closed"
            else:
                e, px, status = len(ix) - 1, side * float(q["close"].iloc[-1]), "open"
            net = px - en - abs(en) * (COST + rule["fin"] * (ix[e] - ix[b]) / np.timedelta64(365, "D"))
            out.append(row | dict(status=status, entry_time=ix[b], entry=side * en, stop=side * sl, target=side * tp if rule["target"] else np.nan,
                                  exit_time=ix[e], exit=side * px, net_r=net / risk))
            busy = ix[e] if status != "open" else np.datetime64("2200")
    return pd.DataFrame(out, columns=[*KEY, "status", "entry_time", "entry", "stop", "target", "exit_time", "exit", "net_r"])


def yahoo(symbol: str, interval: str, period: str) -> pd.DataFrame:
    """Public chart endpoint, no key, no service guarantee. New York time without zone."""
    # range=max is answered with monthly bars, so the whole daily history is asked for by dates
    span = f"range={period}" if period != "max" else f"period1=0&period2={int(pd.Timestamp.now(tz='UTC').timestamp())}"
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol.replace('^', '%5E')}?interval={interval}&{span}"
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-script/1.0"}), timeout=60))["chart"]["result"][0]
    p = r["indicators"]["quote"][0]
    q = pd.DataFrame({k: p[k] for k in ("open", "high", "low", "close")}, index=pd.to_datetime(r["timestamp"], unit="s", utc=True)).dropna()
    q.index = q.index.tz_convert("America/New_York").tz_localize(None).as_unit("ns")
    if interval != "1d":                                                # the bar still forming carries the time of the last tick
        q = q[(q.index.minute % 5 == 0) & (q.index.second == 0)]
    return q[~q.index.duplicated(keep="last")].sort_index()


def scale(fut: pd.DataFrame, cash: pd.DataFrame) -> pd.DataFrame:
    """Future scaled to the cash index at every cash close. Where the ratio jumps (contract roll) the new ratio starts at the bar
    whose own jump fits best, otherwise after the close it was measured at."""
    c = cash["close"][cash.index.isin(fut.index)]
    c = c.groupby(c.index.normalize()).tail(1)
    ratio = c / fut["close"].reindex(c.index)
    f = pd.Series(np.nan, fut.index)
    f.iloc[0] = ratio.iloc[0]
    f[ratio.index] = ratio
    gap = fut["open"] / fut["close"].shift()
    for a, b in zip(ratio.index[:-1], ratio.index[1:]):
        jump = ratio[a] / ratio[b]
        if abs(jump - 1) > 0.003:
            t = (gap[(gap.index > a) & (gap.index <= b)] / jump - 1).abs().idxmin()
            f[t] = ratio[b]
            print(f"contract roll: ratio moved {jump - 1:+.2%}, taken at {t}", file=sys.stderr)
    return fut.mul(f.ffill(), axis=0)


def load(market: str, now: pd.Timestamp) -> tuple[pd.DataFrame, pd.DataFrame]:
    if market in FOREX:
        q, old = yahoo(FOREX[market], "5m", "60d"), yahoo(FOREX[market], "1h", "2y")
        d = sessions(q, True, 5)
        o = sessions(old[old.index.hour != 16], True, 60)               # the 16:00 hour runs past 16:40
        d = pd.concat([o[o.index <= d.index[0]], d.iloc[1:]])           # the first five-minute session is cut short
        d = d[d.index + pd.Timedelta("16h40min") <= now]
    else:
        cash, fut = INDEX[market]
        q = scale(yahoo(fut, "5m", "60d"), yahoo(cash, "5m", "60d"))
        d = yahoo(cash, "1d", "2y").rename(columns={"high": "h", "low": "l", "close": "c"})[["h", "l", "c"]]
        d.index = d.index.normalize()
        d = d[~d.index.duplicated()]
        d = d[d.index + pd.Timedelta("16h5min") <= now]
    print(f"{market}: {len(d)} days to {d.index[-1].date()}, bars {q.index[0]} to {q.index[-1]}", file=sys.stderr)
    if len(d) < 260 or d.index.to_series().diff().max() > pd.Timedelta("6D"):
        raise RuntimeError(f"{market}: daily history is short or has a hole")
    return q, d


def signals(start: str) -> pd.DataFrame:
    now, data = pd.Timestamp.now(tz="America/New_York").tz_localize(None), {}
    for x in (*INDEX, *FOREX):
        data[x] = load(x, now)
    t = pd.concat([trades(card, x, *data[x]) for card, r in RULES.items() for x in r["markets"]])
    late = t[(t["card"] == 39) & (t["status"] == "closed") & (pd.DatetimeIndex(t["exit_time"]).hour != 16)]
    if len(late):
        raise RuntimeError(f"forex exits away from 16:40, check the bars:\n{late}")
    first = max(q.index[0] for q, _ in data.values())
    print(f"signals can be checked from {first.date()}", file=sys.stderr)
    return t[pd.to_datetime(t["signal_day"]) >= max(pd.Timestamp(start), first.normalize() + pd.Timedelta("1D"))]


def book(new: pd.DataFrame, old: pd.DataFrame) -> pd.DataFrame:
    """Finished trades stay as first booked; open trades and waiting orders are replaced by the new run."""
    fin = lambda t: t[~t["status"].isin(["open", "order waiting"])]
    old, new = (t.assign(signal_day=t["signal_day"].astype(str)) for t in (old, new))
    seen = set(map(tuple, fin(old)[KEY].astype(str).to_numpy()))
    new = new[[tuple(k) not in seen for k in new[KEY].astype(str).to_numpy()]]
    lost = old[~old["status"].isin(["order waiting"])].merge(new[KEY].astype({"card": int}), on=KEY, how="left", indicator=True)
    lost = lost[(lost["_merge"] == "left_only") & (lost["status"] == "open")]
    if len(lost):
        raise SystemExit(f"an open trade is missing from the new run, check by hand:\n{lost[KEY]}")
    done = pd.concat([fin(old), fin(new)]).assign(exit_time=lambda t: pd.to_datetime(t["exit_time"])).sort_values("exit_time", kind="stable")
    done["balance"] = (BALANCE * (1 + RISK * done["net_r"].astype(float)).groupby(done["card"].astype(int).where(done["card"].isin(OWN), 0)).cumprod()).round(2)
    return pd.concat([done, new[new["status"].isin(["open", "order waiting"])]], ignore_index=True)


def main() -> None:
    ap = argparse.ArgumentParser(prog="arbbot.ict.forward_set")
    ap.add_argument("cmd", choices=["signals", "book"])
    ap.add_argument("file", nargs="?")
    ap.add_argument("--start", default=START, help="earlier dates only to compare feeds, never to book")
    a = ap.parse_args()
    if a.cmd == "signals":
        signals(a.start).to_csv(sys.stdout, index=False, float_format="%.5f")
        return
    new = pd.read_csv(a.file)
    if (new["signal_day"] < START).any():
        raise SystemExit(f"signals before {START} are not part of the test")
    old = pd.read_csv(LEDGER) if LEDGER.exists() else new.iloc[:0]
    t = book(new, old)
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    t.to_csv(LEDGER, index=False)
    print(t.to_string(index=False))


if __name__ == "__main__":
    main()
