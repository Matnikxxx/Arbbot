"""Load the cached data for a research config into aligned panels, with coverage and quality records."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from arbbot import quality, store, universe
from arbbot.common.config import ResearchConfig
from arbbot.common.marketdata import MarketData


def load(rcfg: ResearchConfig, root: Path | None = None, list_stocks=None) -> dict:
    root = root or store.DATA_DIR
    cands = universe.candidates(rcfg.universe, list_stocks=list_stocks)
    ohlcv = universe.load_ohlcv(cands.symbol, root)
    if not ohlcv:
        raise RuntimeError("no cached price data for this universe: run `python -m arbbot.cli ingest` first")
    closes = pd.DataFrame({s: d.close for s, d in ohlcv.items()}).sort_index()
    cal = quality.consensus_calendar(closes)
    closes = closes.reindex(cal)
    opens = pd.DataFrame({s: d.open for s, d in ohlcv.items()}).reindex(cal)
    vols = pd.DataFrame({s: d.volume for s, d in ohlcv.items()}).reindex(cal)
    per = rcfg.periods
    lo, hi = per.train.start, per.forward.end
    # Universe eligibility over each phase (reported); engines also re-screen inside every window.
    screens = {ph: universe.screen(cands, ohlcv, rcfg.universe, getattr(per, ph).start, getattr(per, ph).end, cal)
               for ph in ("train", "validation", "test")}
    elig = set(screens["train"].loc[screens["train"].eligible, "symbol"])
    for ph in ("validation", "test"):
        elig |= set(screens[ph].loc[screens[ph].eligible, "symbol"])
    keep = [s for s in closes.columns if s in elig]
    meta = store.load_meta(root)
    q = {s: quality.check_symbol(ohlcv[s], cal, pd.Timestamp(lo) - pd.Timedelta(days=per.warmup_days), hi) for s in ohlcv}
    coverage = []
    for s in cands.symbol:
        m, qq = meta.get(s, {}), q.get(s, {})
        coverage.append({"symbol": s, "provider": m.get("provider", "twelvedata"), "adjust": m.get("adjust"),
                         "first": qq.get("first"), "last": qq.get("last"), "observations": qq.get("rows", 0),
                         "missing_sessions": qq.get("missing_sessions"), "missing_pct": qq.get("missing_pct"),
                         "quality_status": qq.get("status", "missing"), "abnormal_moves": len(qq.get("abnormal_moves", {})),
                         "suspected_suspension": qq.get("suspected_suspension"), "unavailable": m.get("unavailable"),
                         "used": s in keep})
    info = cands.set_index("symbol").reindex(keep)
    md = MarketData(closes[keep], opens[keep], vols[keep], info)
    first_any = closes.index.min()
    return {"md": md, "candidates": cands, "screens": screens, "coverage": pd.DataFrame(coverage),
            "quality": q, "calendar": cal, "data_period": {"first": str(first_any.date()), "last": str(closes.index.max().date())},
            "adjustment_probe": meta.get("_adjustment_probe")}


def regime_thresholds(md: MarketData, train_start, train_end) -> tuple[float, float]:
    """Market-volatility regime cut-offs (33rd/67th percentile) fitted on the training period only."""
    vol = md.market.rolling(63).std() * np.sqrt(252)
    v = vol.loc[pd.Timestamp(train_start):pd.Timestamp(train_end)].dropna()
    return (float(v.quantile(1 / 3)), float(v.quantile(2 / 3))) if len(v) else (0.1, 0.25)
