"""Historical data ingestion: universe discovery, credit estimate, cached download, adjustment probe,
quality report and optional Alpaca cross-check. Writes a run record under results/data/."""
from __future__ import annotations

import logging
from datetime import date, timedelta

import pandas as pd

from arbbot import alpaca_data, quality, store, twelvedata as td, universe
from arbbot.common.config import ResearchConfig
from arbbot.common.registry import Run

log = logging.getLogger(__name__)


def run(rcfg: ResearchConfig, max_credits: int | None = None, alpaca_symbols: int = 5, dry_run: bool = False) -> Run:
    r = Run("data", "1.0.0")
    budget = rcfg.data.max_credits if max_credits is None else max_credits
    try:
        cands = universe.candidates(rcfg.universe)
        start = (pd.Timestamp(rcfg.periods.train.start) - pd.Timedelta(days=rcfg.periods.warmup_days)).strftime("%Y-%m-%d")
        end = min(rcfg.periods.forward.end, date.today() - timedelta(days=1)).strftime("%Y-%m-%d")
        todo = store.plan(cands.symbol, start, end)
        est = store.estimate_credits(todo)
        meta = store.load_meta()
        need_probe = "_adjustment_probe" not in meta
        plan = {"universe": rcfg.universe.source, "symbols": len(cands), "to_fetch": len(todo), "estimated_credits": est + 2 * need_probe,
                "budget": budget, "range": [start, end], "credits_per_minute": td._min_interval() and 60 / td._min_interval()}
        r.write("plan.json", plan)
        log.info("ingest plan: %s", plan)
        if dry_run:
            r.finish("completed", headline=plan)
            return r
        usage_before = _usage()
        status = store.update(list(cands.symbol), start, end, max_credits=max(0, budget - 2 * need_probe), adjust=rcfg.data.adjust)
        if need_probe and td.USAGE["credits"] + 2 <= budget:
            sym = rcfg.data.adjustment_probe_symbol
            try:
                a = td.fetch_prices(sym, start="2018-01-01", end="2019-12-31", adjust="splits")
                b = td.fetch_prices(sym, start="2018-01-01", end="2019-12-31", adjust="all")
                probe = quality.probe_adjustment(a, b) | {"symbol": sym}
                meta = store.load_meta()
                meta["_adjustment_probe"] = probe
                store.save_meta(meta)
                status["adjustment_probe"] = probe
            except td.TwelveDataError as e:
                status["adjustment_probe"] = {"error": str(e)}
        ohlcv = universe.load_ohlcv(cands.symbol)
        closes = pd.DataFrame({s: d.close for s, d in ohlcv.items()})
        cal = quality.consensus_calendar(closes) if len(closes.columns) else pd.DatetimeIndex([])
        q = {s: quality.check_symbol(d, cal, start, end) for s, d in ohlcv.items()}
        alp = {"status": "skipped: ALPACA_API_KEY_ID / ALPACA_API_SECRET_KEY not set"}
        if alpaca_data.available() and ohlcv:
            alp = {"feed": "iex", "note": "IEX is a single venue, not the consolidated SIP tape", "symbols": {}}
            for s in list(ohlcv)[:alpaca_symbols]:
                try:
                    a = alpaca_data.daily_bars(s, "2024-01-01", "2024-12-31", feed="iex")
                    alp["symbols"][s] = alpaca_data.compare(ohlcv[s].loc["2024"], a, "iex")
                except alpaca_data.AlpacaDataError as e:
                    alp["symbols"][s] = {"error": str(e)}
        r.write("quality.json", q)
        r.write("download_status.json", status | {"usage": dict(td.USAGE), "vendor_usage_before": usage_before,
                                                  "vendor_usage_after": _usage()})
        r.write("alpaca_validation.json", alp)
        cov = pd.DataFrame([{"symbol": s, **{k: v for k, v in qq.items() if k != "abnormal_moves"},
                             "abnormal_moves": len(qq.get("abnormal_moves", {}))} for s, qq in q.items()])
        cov.to_csv(r.dir / "coverage.csv", index=False)
        failed = len(status["failed"])
        r.finish("completed" if not status["skipped_budget"] else "partial",
                 data_period={"first": str(cal.min().date()) if len(cal) else None, "last": str(cal.max().date()) if len(cal) else None},
                 headline={"symbols_cached": len(ohlcv), "fetched": len(status["fetched"]), "failed": failed,
                           "skipped_budget": len(status["skipped_budget"]), "credits_used": td.USAGE["credits"]})
    except Exception as e:
        r.manifest["errors"].append(f"{type(e).__name__}: {e}")
        r.finish("failed")
        raise
    return r


def _usage():
    try:
        return td.api_usage()
    except td.TwelveDataError as e:
        return {"error": str(e)}
