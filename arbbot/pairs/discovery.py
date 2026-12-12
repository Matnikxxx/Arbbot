"""Pair discovery funnel on one formation window (PAIRS_TRADING.md Section 7).

Stages: economic prior (same industry or sector) -> data completeness and liquidity in the window
-> return-correlation pre-filter -> Engle-Granger (both directions) -> Benjamini-Hochberg FDR across
all tested pairs -> positive hedge ratio, half-life and beta-stability filters -> tradability versus
cost -> Johansen cross-check (recorded, not a gate) -> top pairs by p-value with per-stock caps.
Only data inside the formation window is used.
"""
from __future__ import annotations

import itertools

import numpy as np
import pandas as pd

from arbbot.pairs import stats
from arbbot.pairs.config import PairsParams


def discover(closes: pd.DataFrame, volumes: pd.DataFrame, info: pd.DataFrame, p: PairsParams,
             round_trip_cost: float, min_price: float, min_dollar_volume: float) -> tuple[pd.DataFrame, dict]:
    """closes/volumes: formation window only. info: symbol-indexed frame with sector, industry.

    round_trip_cost: cost per $ of gross notional to open and close (fraction, e.g. 0.0012).
    Returns (all tested candidates with statistics, stage counts).
    """
    counts = {}
    complete = closes.columns[closes.notna().all()]
    last = closes.iloc[-1]
    dv = (closes * volumes).tail(63).mean()
    liquid = [s for s in complete if last[s] >= min_price and dv.get(s, 0) >= min_dollar_volume]
    counts["stocks_in_window"] = int(closes.shape[1])
    counts["stocks_eligible"] = len(liquid)
    groups = info.loc[[s for s in liquid if s in info.index]].groupby(p.group_by).groups
    pairs = [tuple(sorted(c)) for g in groups.values() for c in itertools.combinations(list(g), 2)]
    counts["candidate_pairs"] = len(pairs)
    logp = np.log(closes[liquid])
    rets = logp.diff().dropna()
    corr = rets.corr()
    rows = []
    for a, b in pairs:
        rec = {"y": a, "x": b, "sector": info.at[a, "sector"], "industry": info.at[a, "industry"],
               "industry_x": info.at[b, "industry"], "return_corr": float(corr.at[a, b])}
        if rec["return_corr"] < p.min_return_corr:
            rec["stage_failed"] = "correlation"
            rows.append(rec)
            continue
        y, x = logp[a].values, logp[b].values
        rec.update(stats.engle_granger(y, x))
        rows.append(rec)
    df = pd.DataFrame(rows)
    if "stage_failed" not in df:
        df["stage_failed"] = None
    df["stage_failed"] = df["stage_failed"].astype(object)
    counts["passed_correlation"] = int((df["stage_failed"] != "correlation").sum()) if len(df) else 0
    if df.empty or "eg_p" not in df:
        df["selected"] = False
        return df, counts | {k: 0 for k in ("passed_coint", "passed_fdr", "passed_filters", "selected")}
    tested = df["eg_p"].notna()
    counts["tested_coint"] = int(tested.sum())
    raw = tested & (df["eg_p"] <= p.coint_pvalue)
    counts["passed_coint"] = int(raw.sum())
    fdr_mask = np.zeros(len(df), bool)
    if p.fdr == "bh":
        idx = np.nonzero(tested.values)[0]
        fdr_mask[idx] = stats.benjamini_hochberg(df.loc[tested, "eg_p"].values, p.fdr_q)
        sig = raw & fdr_mask
    else:
        sig = raw
    counts["passed_fdr"] = int(sig.sum())
    df.loc[tested & ~raw, "stage_failed"] = "cointegration"
    df.loc[raw & ~sig, "stage_failed"] = "fdr"
    for i in df.index[sig]:
        a, b = df.at[i, "y"], df.at[i, "x"]
        y, x = logp[a].values, logp[b].values
        alpha, beta = stats.ols(y, x)
        s = y - alpha - beta * x
        hl = stats.half_life(s)
        sd = float(s.std(ddof=1))
        edge = p.tradability_move_z * sd / (1 + abs(beta))
        df.loc[i, ["alpha", "beta", "half_life", "spread_sd", "beta_instability", "edge_per_gross"]] = [
            alpha, beta, hl, sd, stats.beta_instability(y, x), edge]
        df.loc[i, list(stats.johansen(y, x).keys())] = list(stats.johansen(y, x).values())
        if not beta > 0:
            df.at[i, "stage_failed"] = "hedge_ratio_sign"
        elif not (p.half_life_min <= hl <= p.half_life_max):
            df.at[i, "stage_failed"] = "half_life"
        elif df.at[i, "beta_instability"] > p.max_beta_instability:
            df.at[i, "stage_failed"] = "beta_instability"
        elif edge < p.min_edge_cost_ratio * round_trip_cost:
            df.at[i, "stage_failed"] = "tradability"
    ok = sig & df["stage_failed"].isna()
    counts["passed_filters"] = int(ok.sum())
    chosen, per_stock = [], {}
    for i in df.loc[ok].sort_values("eg_p").index:
        a, b = df.at[i, "y"], df.at[i, "x"]
        if per_stock.get(a, 0) >= p.max_pairs_per_stock or per_stock.get(b, 0) >= p.max_pairs_per_stock:
            continue
        chosen.append(i)
        per_stock[a] = per_stock.get(a, 0) + 1
        per_stock[b] = per_stock.get(b, 0) + 1
        if len(chosen) >= p.max_pairs:
            break
    df["selected"] = df.index.isin(chosen)
    counts["selected"] = len(chosen)
    return df, counts
