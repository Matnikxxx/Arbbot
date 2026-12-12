"""Turn a backtest result into serialisable phase summaries (strategy-neutral)."""
from __future__ import annotations

import pandas as pd

from arbbot.common import metrics


def summarise(res: dict, regime: pd.Series | None = None, series: bool = True) -> dict:
    eq = res["equity"]
    m = metrics.performance(eq, res.get("trades"), res.get("gross"), res.get("net"), res.get("traded"),
                            res.get("trading_costs"), res.get("borrow_costs"))
    be = res.get("beta_exposure")
    if be is not None and len(be):
        m["avg_abs_beta_exposure"] = float(be.abs().mean())
        m["max_abs_beta_exposure"] = float(be.abs().max())
    sn = res.get("max_sector_net")
    if sn is not None and len(sn):
        m["avg_max_sector_net"] = float(sn.mean())
    out = {"metrics": m, "rejected_orders": len(res.get("rejected", [])),
           "open_positions_at_end": len(res.get("open_positions", {}))}
    out.update(metrics.period_returns(eq))
    if regime is not None:
        out["by_regime"] = metrics.by_regime(eq, regime)
    if series:
        out["equity"] = {str(d.date()): round(float(v), 2) for d, v in eq.items()}
        dd = metrics.drawdown(eq)
        out["drawdown"] = {str(d.date()): round(float(v), 5) for d, v in dd.items()}
        if res.get("gross") is not None:
            ge = (res["gross"] / eq.reindex(res["gross"].index)).dropna()
            out["gross_exposure"] = {str(d.date()): round(float(v), 4) for d, v in ge.items()}
        if be is not None and len(be):
            out["beta_exposure_series"] = {str(d.date()): round(float(v), 5) for d, v in be.items()}
    return out


def daily_sharpe(res: dict) -> float:
    r = res["equity"].pct_change().dropna()
    return float(r.mean() / r.std()) if r.std() > 0 else 0.0


def break_even_cost_bps(gross: dict, net: dict) -> float | None:
    """All-in bps per $ traded at which net return would be zero, from gross/net annual returns and turnover."""
    g, n = gross["metrics"], net["metrics"]
    t = n.get("avg_daily_turnover")
    if not t:
        return None
    borrow_ann = (n.get("borrow_costs", 0) / n["start_equity"]) / max(n["days"] / 252, 1e-9)
    return float((g["annual_return"] - borrow_ann) / (t * 252) * 1e4)
