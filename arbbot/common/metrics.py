"""Generic performance and risk metrics (definitions follow PAIRS_TRADING.md Section 26).

Inputs are a daily equity series and optionally a trade table with a `pnl` column and a
`holding_days` column. 252 trading days per year; risk-free rate 0 unless given.
"""
from __future__ import annotations

import math

import numpy as np
import pandas as pd
from scipy import stats

ANN = 252


def drawdown(equity: pd.Series) -> pd.Series:
    return equity / equity.cummax() - 1


def _recovery_days(equity: pd.Series) -> int | None:
    """Trading days from the max-drawdown trough back to the prior peak (None if not recovered)."""
    dd = drawdown(equity)
    if dd.empty or dd.min() == 0:
        return 0
    trough = dd.idxmin()
    peak = equity.loc[:trough].max()
    after = equity.loc[trough:]
    rec = after[after >= peak]
    return None if rec.empty else int(len(equity.loc[trough:rec.index[0]]) - 1)


def sharpe(r: pd.Series) -> float:
    s = r.std()
    return float(math.sqrt(ANN) * r.mean() / s) if s and s > 0 else 0.0


def sharpe_se(r: pd.Series) -> float:
    """Approximate standard error of the annualised Sharpe ratio for i.i.d. returns (Lo, 2002)."""
    n = len(r)
    if n < 3:
        return float("nan")
    sr_d = r.mean() / r.std() if r.std() > 0 else 0.0
    return float(math.sqrt((1 + 0.5 * sr_d ** 2) / n) * math.sqrt(ANN))


def probabilistic_sharpe(r: pd.Series, sr_benchmark_daily: float = 0.0) -> float:
    """PSR: probability the true daily Sharpe exceeds the benchmark, adjusting for skew and kurtosis
    (Bailey and Lopez de Prado). Returns NaN for too few observations."""
    n = len(r)
    if n < 30 or r.std() == 0:
        return float("nan")
    sr = r.mean() / r.std()
    g3, g4 = stats.skew(r), stats.kurtosis(r, fisher=False)
    denom = math.sqrt(max(1 - g3 * sr + (g4 - 1) / 4 * sr ** 2, 1e-12))
    return float(stats.norm.cdf((sr - sr_benchmark_daily) * math.sqrt(n - 1) / denom))


def deflated_sharpe(r: pd.Series, trial_sharpes_daily: list[float]) -> float:
    """DSR: PSR against the expected maximum Sharpe of N trials (Bailey and Lopez de Prado, 2014).

    trial_sharpes_daily: daily (non-annualised) Sharpe ratios of all configurations tried.
    """
    N = len(trial_sharpes_daily)
    if N < 2:
        return probabilistic_sharpe(r, 0.0)
    v = float(np.var(trial_sharpes_daily, ddof=1))
    g = 0.5772156649
    z1, z2 = stats.norm.ppf(1 - 1 / N), stats.norm.ppf(1 - 1 / (N * math.e))
    sr0 = math.sqrt(max(v, 0)) * ((1 - g) * z1 + g * z2)
    return probabilistic_sharpe(r, sr0)


def performance(equity: pd.Series, trades: pd.DataFrame | None = None, gross_exposure: pd.Series | None = None,
                net_exposure: pd.Series | None = None, traded: pd.Series | None = None,
                costs: float | None = None, borrow: float | None = None) -> dict:
    equity = equity.dropna()
    if len(equity) < 2:
        return {"days": int(len(equity)), "insufficient": True}
    r = equity.pct_change().dropna()
    n = len(r)
    total = equity.iloc[-1] / equity.iloc[0] - 1
    yrs = n / ANN
    cagr = (equity.iloc[-1] / equity.iloc[0]) ** (1 / yrs) - 1 if equity.iloc[-1] > 0 else -1.0
    vol = r.std() * math.sqrt(ANN)
    down = r[r < 0]
    sortino = float(math.sqrt(ANN) * r.mean() / down.std()) if len(down) > 1 and down.std() > 0 else 0.0
    mdd = float(drawdown(equity).min())
    out = {
        "start": str(equity.index[0].date()), "end": str(equity.index[-1].date()), "days": int(n),
        "start_equity": float(equity.iloc[0]), "end_equity": float(equity.iloc[-1]),
        "net_profit": float(equity.iloc[-1] - equity.iloc[0]),
        "total_return": float(total), "annual_return": float(r.mean() * ANN), "cagr": float(cagr),
        "volatility": float(vol), "sharpe": sharpe(r), "sharpe_se": sharpe_se(r),
        "sharpe_t": float(sharpe(r) / sharpe_se(r)) if sharpe_se(r) and sharpe_se(r) > 0 else 0.0,
        "psr": probabilistic_sharpe(r), "sortino": sortino, "max_drawdown": mdd,
        "calmar": float(cagr / abs(mdd)) if mdd < 0 else 0.0,
        "recovery_days": _recovery_days(equity),
        "skew": float(stats.skew(r)) if n > 2 else 0.0, "kurtosis": float(stats.kurtosis(r)) if n > 3 else 0.0,
        "worst_day": float(r.min()), "var_95": float(np.percentile(r, 5)),
        "es_95": float(r[r <= np.percentile(r, 5)].mean()),
    }
    if gross_exposure is not None and len(gross_exposure):
        out["avg_gross_exposure"] = float((gross_exposure / equity.reindex(gross_exposure.index)).mean())
    if net_exposure is not None and len(net_exposure):
        out["avg_net_exposure"] = float((net_exposure / equity.reindex(net_exposure.index)).mean())
    if traded is not None and len(traded):
        out["avg_daily_turnover"] = float((traded / equity.reindex(traded.index).shift(1).fillna(equity.iloc[0])).mean())
    if costs is not None:
        out["trading_costs"] = float(costs)
    if borrow is not None:
        out["borrow_costs"] = float(borrow)
    if trades is not None and len(trades):
        p = trades["pnl"]
        wins, losses = p[p > 0], p[p <= 0]
        out.update({
            "trades": int(len(p)), "win_rate": float((p > 0).mean()),
            "avg_win": float(wins.mean()) if len(wins) else 0.0,
            "avg_loss": float(losses.mean()) if len(losses) else 0.0,
            "expectancy": float(p.mean()),
            "profit_factor": float(wins.sum() / -losses.sum()) if losses.sum() < 0 else float("inf") if len(wins) else 0.0,
            "avg_holding_days": float(trades["holding_days"].mean()) if "holding_days" in trades else None,
        })
    else:
        out["trades"] = 0
    return out


def period_returns(equity: pd.Series) -> dict:
    m = equity.resample("ME").last().pct_change().dropna()
    y = equity.resample("YE").last().pct_change().dropna()
    # First partial month/year measured from the start of the series.
    if len(equity):
        fm = equity.resample("ME").last()
        if len(fm):
            m = pd.concat([pd.Series([fm.iloc[0] / equity.iloc[0] - 1], index=[fm.index[0]]), m])
        fy = equity.resample("YE").last()
        if len(fy):
            y = pd.concat([pd.Series([fy.iloc[0] / equity.iloc[0] - 1], index=[fy.index[0]]), y])
    return {"monthly": {d.strftime("%Y-%m"): float(v) for d, v in m.items()},
            "annual": {d.strftime("%Y"): float(v) for d, v in y.items()}}


def regime_labels(market_returns: pd.Series, thresholds: tuple[float, float]) -> pd.Series:
    """Volatility regime per day from 63-day realised market vol (known at t), using fixed thresholds
    estimated on training data only."""
    vol = market_returns.rolling(63).std() * math.sqrt(ANN)
    lab = pd.Series("normal", index=market_returns.index)
    lab[vol <= thresholds[0]] = "calm"
    lab[vol >= thresholds[1]] = "stressed"
    lab[vol.isna()] = "unknown"
    return lab


def by_regime(equity: pd.Series, labels: pd.Series) -> dict:
    r = equity.pct_change().dropna()
    lab = labels.reindex(r.index).fillna("unknown")
    out = {}
    for k, g in r.groupby(lab):
        out[k] = {"days": int(len(g)), "annual_return": float(g.mean() * ANN),
                  "volatility": float(g.std() * math.sqrt(ANN)) if len(g) > 1 else 0.0, "sharpe": sharpe(g)}
    return out
