"""Daily forward test of the frozen day-trading strategy (research/ICT/12_DAY_TRADING_SLOTS). [Experimental]

Simulation only: no orders. Kept apart from backtests (ledger in forward/). Rules frozen in
configs/ict/daytrade.json (s60_all_rr1.5, no filters); markets and costs in configs/ict/forward.json.

  python -m arbbot.ict.forward signals --date YYYY-MM-DD > trades.csv   (needs TWELVE_DATA_API_KEY; GitHub)
  python -m arbbot.ict.forward ledger trades.csv --date YYYY-MM-DD      (local; updates forward/ledger.csv, days.csv)

Balance: starts at the config's start_balance; each trade risks risk_pct of the balance at the time
the trade is booked, trades booked in fill order. shortcut: overlapping trades are booked one after
another, not with the balance at their exact fill time; switch to an event queue if overlaps matter.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

import pandas as pd

from arbbot.ict import cem, daytrade, dukascopy

CFG = Path("configs/ict/forward.json")
LEDGER = Path("forward/ledger.csv")
DAYS = Path("forward/days.csv")
COLS = ["date", "market", "slot", "side", "fill_time", "entry", "stop", "target", "exit_time", "exit", "reason",
        "net_r", "risk_usd", "pnl_usd", "balance"]


def _yahoo(m: dict, d: pd.Timestamp) -> pd.DataFrame:
    """1-minute bars from Yahoo Finance's public chart endpoint (futures trade ~23 h/day; Yahoo keeps
    1-minute history for about 30 days). Unofficial endpoint, no key; spread assumed."""
    a = int(pd.Timestamp(d - pd.Timedelta(days=1), tz="UTC").timestamp())
    b = int(pd.Timestamp(d + pd.Timedelta(days=1), tz="UTC").timestamp())
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{m['symbol']}?interval=1m&period1={a}&period2={b}"
    req = urllib.request.Request(u, headers={"User-Agent": "arbbot-research/1.0 (daily forward test)"})
    r = json.load(urllib.request.urlopen(req, timeout=60))["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    df = pd.DataFrame({k: q[k] for k in ("open", "high", "low", "close")},
                      index=pd.to_datetime(r["timestamp"], unit="s", utc=True)).dropna()
    med = float(df["close"].median())
    if not m["price_range"][0] <= med <= m["price_range"][1]:
        raise ValueError(f"{m['symbol']}: median price {med} outside {m['price_range']}")
    df["spread"] = float(m["assumed_spread"])
    return df


def _load(m: dict, d: pd.Timestamp, dc: dict, cfg: dict) -> pd.DataFrame:
    if m.get("source") == "yahoo":
        return _yahoo(m, d)
    elif m.get("source") == "dukascopy":   # 24-hour index CFDs with measured bid/ask spread
        cache = Path("data/ict/dukascopy")
        # NY slots 01:00-16:00 fall inside UTC day d; UTC day d-1 is the ATR warm-up.
        dukascopy.download(m["symbol"], (d - pd.Timedelta(days=1)).date(), d.date(), cache, cfg.get("pause_seconds", 5.0))
        return dukascopy.load(m["symbol"], (d - pd.Timedelta(days=1)).date(), d.date(), cache, m["divisor"], tuple(m["price_range"]))
    else:
        return cem._twelvedata(m, dc)


def signals(day: str, cfg: dict, cache: dict | None = None) -> pd.DataFrame:
    frozen = json.loads(Path("configs/ict/daytrade.json").read_text())["frozen"]
    cand = next(c for c in json.loads(Path("configs/ict/daytrade.json").read_text())["candidates"] if c["name"] == frozen["candidate"])
    w = daytrade.windows(cand["slot"], cand["hours"], cand["rr_min"])
    if cfg.get("session_windows"):   # a strategy with its own session windows (winrate.run_grid)
        from arbbot.ict import winrate
        w = winrate._session_windows(cfg["session_windows"], cfg["rr_min"], cfg.get("bar_minutes", 1))
        for x in w:
            x["k_disp"] = cfg.get("k_disp", 1.5)
    d = pd.Timestamp(day)
    dc = {"start": f"{d - pd.Timedelta(days=4):%Y-%m-%d}", "end": f"{d:%Y-%m-%d}"}   # days before = ATR warm-up
    out = []
    for m in cfg["markets"]:
        try:
            if cache is not None and m.get("source") not in ("yahoo", "dukascopy"):   # multi-day replay: one fetch per market
                if m["name"] not in cache:
                    cache[m["name"]] = _load(m, d, cache["_dc"], cfg)
                df = cache[m["name"]]
            else:
                df = _load(m, d, dc, cfg)
        except Exception as e:   # one market without data must not drop the others
            print(f"{m['name']}: no data on {day} ({type(e).__name__}: {e})", file=sys.stderr)
            continue
        if cfg.get("bar_minutes", 1) > 1:
            from arbbot.ict import winrate
            df = winrate.resample(df, cfg["bar_minutes"])
        day_bars = df[df.index.tz_convert("America/New_York").date == d.date()]
        print(f"{m['name']}: {len(day_bars)} bars on {day}, "
              f"{day_bars.index.min().tz_convert('America/New_York') if len(day_bars) else '-'} to "
              f"{day_bars.index.max().tz_convert('America/New_York') if len(day_bars) else '-'} NY", file=sys.stderr)
        j = cem.journal(df, w, cfg["costs"])
        if len(j) and cfg.get("exit_variant"):   # alternative exit management (winrate.py), same entries
            from arbbot.ict import winrate
            j["net_r"] = winrate.variant_r(df, j, cfg["exit_variant"], cfg["costs"]["slippage_spread_mult_on_stops"])
        if len(j) and cfg.get("learned_rules"):   # rules adopted by winrate.run_learn
            from arbbot.ict import winrate
            j = j[winrate.features(j)[cfg["learned_rules"]].all(axis=1)]
        if len(j):
            j = cem.apply(j[j["date"] == d.date()], frozen["rules"])
            out.append(j.assign(market=m["name"]))
    if not out:
        return pd.DataFrame(columns=["date", "market"])
    return pd.concat(out).sort_values("fill_time")


def ledger(trades: pd.DataFrame, cfg: dict, day: str, path: Path = LEDGER, days_path: Path = DAYS) -> pd.DataFrame:
    """Book one day's trades (possibly none): append to the ledger, compound the balance, add a days row.
    Refuses a day already booked."""
    old = pd.read_csv(path) if path.exists() else pd.DataFrame(columns=COLS)
    dd = pd.read_csv(days_path) if days_path.exists() else pd.DataFrame(columns=["date", "trades", "day_pnl_usd", "balance"])
    if day in set(dd["date"].astype(str)) | set(old["date"].astype(str)):
        raise SystemExit(f"already booked: {day}")
    trades = trades[trades["date"].astype(str) == day] if len(trades) else trades
    bal0 = bal = float(dd["balance"].iloc[-1]) if len(dd) else float(cfg["start_balance"])
    rows = []
    for r in trades.sort_values("fill_time").itertuples():
        risk = bal * cfg["risk_pct"] / 100
        pnl = risk * r.net_r
        bal += pnl
        rows.append({"date": str(r.date), "market": r.market, "slot": r.window, "side": "long" if r.dir == 1 else "short",
                     "fill_time": str(r.fill_time)[11:16], "entry": round(r.entry, 5), "stop": round(r.stop, 5),
                     "target": round(r.target, 5), "exit_time": str(r.exit_time)[11:16], "exit": round(r.exit, 5),
                     "reason": r.reason, "net_r": round(r.net_r, 2), "risk_usd": round(risk, 2),
                     "pnl_usd": round(pnl, 2), "balance": round(bal, 2)})
    new = pd.concat([old, pd.DataFrame(rows, columns=COLS)]) if rows else old
    path.parent.mkdir(parents=True, exist_ok=True)
    new.to_csv(path, index=False)
    dd = pd.concat([dd, pd.DataFrame([{"date": day, "trades": len(rows), "day_pnl_usd": round(bal - bal0, 2),
                                         "balance": round(bal, 2)}])])
    dd.to_csv(days_path, index=False)
    return pd.DataFrame(rows, columns=COLS)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="arbbot.ict.forward")
    ap.add_argument("cmd", choices=["signals", "ledger"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--date")
    ap.add_argument("--config", default=str(CFG))
    a = ap.parse_args(argv)
    cfg = json.loads(Path(a.config).read_text())
    if a.cmd == "signals":
        out, days = [], a.date.split(",")   # comma-separated dates for a multi-day replay
        cache = {"_dc": {"start": f"{pd.Timestamp(min(days)) - pd.Timedelta(days=4):%Y-%m-%d}", "end": max(days)}} if len(days) > 1 else None
        for day in days:
            try:
                out.append(signals(day, cfg, cache))
            except Exception as e:   # e.g. Yahoo keeps 1-minute bars only ~30 days
                print(f"{day}: no data ({type(e).__name__}: {e})", file=sys.stderr)
        pd.concat(out).drop(columns=["fill_pos", "exit_pos", "order_pos"], errors="ignore").to_csv(sys.stdout, index=False)
    else:
        # each strategy keeps its own ledger (configs may name one); never mixed
        print(ledger(pd.read_csv(a.arg), cfg, a.date, Path(cfg.get("ledger", LEDGER)), Path(cfg.get("days", DAYS))).to_string(index=False))


if __name__ == "__main__":
    main()
