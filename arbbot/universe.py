"""Stock-universe discovery and eligibility screening (strategy-neutral).

Survivorship note: the bundled universe file and exchange listings describe *current* listings.
No point-in-time constituent history is available on the free data plan, so every run built on
them is classified "survivorship-biased (current constituents)" in its manifest and reports.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from arbbot.common.config import UniverseConfig

SURVIVORSHIP_NOTE = ("Universe = current listings/constituents applied to the past (no point-in-time membership "
                     "or delisted securities available). Results are survivorship-biased and likely optimistic.")


def candidates(cfg: UniverseConfig, list_stocks=None) -> pd.DataFrame:
    """Raw candidate list with symbol, name, sector, industry, source."""
    kind, arg = cfg.source.split(":", 1)
    if kind == "csv":
        df = pd.read_csv(arg)
    elif kind == "symbols":
        df = pd.DataFrame({"symbol": [s.strip().upper() for s in arg.split(",") if s.strip()]})
    else:  # exchange listing
        if list_stocks is None:
            from arbbot.twelvedata import list_stocks
        df = list_stocks(arg)
        df = df[df.get("type", "Common Stock") == "Common Stock"] if "type" in df else df
        df = df.rename(columns={"name": "name"})[["symbol", "name"]].drop_duplicates("symbol")
    for c in ("name", "sector", "industry"):
        if c not in df:
            df[c] = "Unknown"
    df["source"] = cfg.source
    return df[["symbol", "name", "sector", "industry", "source"]].fillna("Unknown").reset_index(drop=True)


def screen(cands: pd.DataFrame, ohlcv: dict[str, pd.DataFrame], cfg: UniverseConfig,
           start, end, calendar: pd.DatetimeIndex) -> pd.DataFrame:
    """Eligibility as of the window [start, end] using only data inside it.

    Call with the estimation window available at a decision date to keep screening point-in-time.
    """
    f = cfg.filters
    rows = []
    cal = calendar[(calendar >= pd.Timestamp(start)) & (calendar <= pd.Timestamp(end))]
    for _, c in cands.iterrows():
        s = c.symbol
        df = ohlcv.get(s)
        rec = dict(c)
        rec["provider"] = "twelvedata"
        reason = None
        if c.sector in f.exclude_sectors or (f.include_sectors and c.sector not in f.include_sectors):
            reason = "sector filter"
        if df is None or df.empty:
            reason = reason or "no data"
            rec.update(eligible=False, exclusion_reason=reason, observations=0)
            rows.append(rec)
            continue
        w = df.loc[start:end]
        obs = len(w)
        span = (w.index.max() - w.index.min()).days * 252 / 365 if obs else 0
        cal_in = cal[(cal >= w.index.min()) & (cal <= w.index.max())] if obs else cal[:0]
        missing = 1 - obs / len(cal_in) if len(cal_in) else 1.0
        last = w.close.iloc[-1] if obs else np.nan
        dv = (w.close * w.volume).tail(63).mean() if obs and "volume" in w else np.nan
        rec.update(observations=int(obs), first=str(w.index.min().date()) if obs else None,
                   last=str(w.index.max().date()) if obs else None, last_price=float(last),
                   avg_dollar_volume_63d=float(dv) if dv == dv else None, missing_pct=float(missing))
        if reason is None:
            if obs < f.min_observations:
                reason = f"observations {obs} < {f.min_observations}"
            elif span < f.min_history_days * 0.97:
                reason = f"history {span:.0f}d < {f.min_history_days}d"
            elif missing > f.max_missing_pct:
                reason = f"missing {missing:.1%} > {f.max_missing_pct:.1%}"
            elif not last >= f.min_price:
                reason = f"price {last:.2f} < {f.min_price}"
            elif not (dv >= f.min_dollar_volume):
                reason = "dollar volume below minimum"
        rec["eligible"] = reason is None
        rec["exclusion_reason"] = reason
        rows.append(rec)
    out = pd.DataFrame(rows)
    elig = out[out.eligible].sort_values("avg_dollar_volume_63d", ascending=False)
    if len(elig) > f.max_size:
        drop = elig.index[f.max_size:]
        out.loc[drop, "eligible"] = False
        out.loc[drop, "exclusion_reason"] = "beyond max universe size (ranked by dollar volume)"
    return out


def load_ohlcv(symbols, root: Path | None = None) -> dict[str, pd.DataFrame]:
    from arbbot import store
    root = root or store.DATA_DIR
    out = {}
    for s in symbols:
        df = store.load(s, root)
        if df is not None:
            out[s] = df
    return out
