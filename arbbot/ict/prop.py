"""Prop-firm challenge replay of a backtest trade journal (analysis, not a trial; no orders).

Each attempt starts on a Monday of the journal and plays the trades that follow, in exit order, through the
phases of one rule set. Risk per trade is a fixed percent of the starting balance. A trading day is the
New York calendar date of the exit. Rule sets are generic and ASSUMED (typical published terms), not any
firm's verified rules.

shortcut: closed-trade equity only (no floating P&L of open trades), so daily and max-loss breaches can be
missed when several positions are open at once; model bar-level equity if a firm's rule is that tight.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

NY = "America/New_York"


def _phase(tr: pd.DataFrame, i: int, ph: dict, rules: dict, risk: float):
    """Play trades from index i. Returns (outcome, next index, trading days). Balances in % of start."""
    bal, peak, day, day_start, pnl_by_day, n_days = 100.0, 100.0, None, 100.0, {}, 0
    floor_trail = rules.get("trailing_max_loss")
    for k in range(i, len(tr)):
        d = tr["day"].iat[k]
        if d != day:
            if day is not None and ph.get("max_days") and n_days >= ph["max_days"]:
                return "timeout", k, n_days
            day, day_start, n_days = d, bal, n_days + 1
        bal += tr["net_r"].iat[k] * risk
        pnl_by_day[d] = pnl_by_day.get(d, 0.0) + tr["net_r"].iat[k] * risk
        peak = max(peak, bal)
        if bal <= day_start - rules["daily_loss"]:
            return "fail_daily", k + 1, n_days
        floor = min(100.0, peak - floor_trail) if floor_trail else 100.0 - rules["max_loss"]
        if bal <= floor:
            return "fail_max", k + 1, n_days
        profit = bal - 100.0
        last_of_day = k + 1 == len(tr) or tr["day"].iat[k + 1] != d
        if last_of_day and profit >= ph["target"] and n_days >= rules.get("min_days", 0):
            best = max(pnl_by_day.values())
            if not rules.get("consistency") or best <= rules["consistency"] * profit:
                return "pass", k + 1, n_days
    return "unfinished", len(tr), n_days


def simulate(trades: pd.DataFrame, rules: dict, risk_pct: float) -> dict:
    """trades: columns exit_time (UTC) and net_r. One attempt per Monday; all phases must pass."""
    tr = trades.dropna(subset=["exit_time"]).copy()
    tr["exit_time"] = pd.to_datetime(tr["exit_time"].astype(str), utc=True)
    tr = tr.sort_values("exit_time").reset_index(drop=True)
    tr["day"] = tr["exit_time"].dt.tz_convert(NY).dt.date
    days = pd.to_datetime(pd.Series(tr["day"].unique()))
    starts = sorted({(d - pd.Timedelta(days=d.weekday())).date() for d in days})
    res = []
    for s in starts:
        i = int(np.searchsorted(tr["day"].to_numpy(), s))
        tot, out = 0, "pass"
        for ph in rules["phases"]:
            out, i, n = _phase(tr, i, ph, rules, risk_pct)
            tot += n
            if out != "pass":
                break
        res.append({"start": s, "outcome": out, "days": tot})
    r = pd.DataFrame(res)
    done = r[r.outcome != "unfinished"]
    p = done[done.outcome == "pass"]
    return {"rules": rules["name"], "risk_pct": risk_pct, "attempts": len(done), "unfinished": int((r.outcome == "unfinished").sum()),
            "pass_pct": round(100 * len(p) / len(done), 1) if len(done) else None,
            "fail_daily_pct": round(100 * (done.outcome == "fail_daily").mean(), 1) if len(done) else None,
            "fail_max_pct": round(100 * (done.outcome == "fail_max").mean(), 1) if len(done) else None,
            "timeout_pct": round(100 * (done.outcome == "timeout").mean(), 1) if len(done) else None,
            "median_days_to_pass": float(p["days"].median()) if len(p) else None}


def day_stats(trades: pd.DataFrame) -> dict:
    """Worst day and worst losing streak in R, from the same journal."""
    t = trades.dropna(subset=["exit_time"]).copy()
    t["exit_time"] = pd.to_datetime(t["exit_time"].astype(str), utc=True)
    t = t.sort_values("exit_time")
    by_day = t.groupby(t["exit_time"].dt.tz_convert(NY).dt.date)["net_r"].sum()
    eq = t["net_r"].cumsum()
    streak = best = 0
    for x in t["net_r"]:
        streak = streak + 1 if x <= 0 else 0
        best = max(best, streak)
    return {"trades": len(t), "days": len(by_day), "worst_day_r": round(float(by_day.min()), 2), "best_day_r": round(float(by_day.max()), 2),
            "max_dd_r": round(float((eq.cummax() - eq).max()), 2), "longest_non_win_streak": best}


def report(trades: pd.DataFrame, cfg: dict) -> list[str]:
    ds = day_stats(trades)
    L = ["", "## Prop-firm challenge replay (assumed generic rules, closed-trade equity)", "",
         f"Trades {ds['trades']}, trading days {ds['days']}, worst day {ds['worst_day_r']}R, best day {ds['best_day_r']}R, "
         f"max drawdown {ds['max_dd_r']}R, longest run without a win {ds['longest_non_win_streak']} trades.", "",
         "| Rules | Risk % | Attempts | Pass % | Fail daily % | Fail max % | Timeout % | Median days to pass | Unfinished |",
         "|---|---|---|---|---|---|---|---|---|"]
    for rules in cfg["rule_sets"]:
        for rk in cfg["risk_pct"]:
            s = simulate(trades, rules, rk)
            L.append(f"| {s['rules']} | {rk} | {s['attempts']} | {s['pass_pct']} | {s['fail_daily_pct']} | {s['fail_max_pct']} | "
                     f"{s['timeout_pct']} | {s['median_days_to_pass']} | {s['unfinished']} |")
    return L
