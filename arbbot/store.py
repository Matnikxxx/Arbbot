"""Local price cache: one Parquet file per symbol plus a JSON metadata file.

The cache lives in data/ (git-ignored; vendor data is not committed). Downloads are incremental
and resumable: each symbol is saved as soon as it arrives, so a rerun only fetches what is missing.
"""
from __future__ import annotations

import json
import logging
import math
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from arbbot import twelvedata as td

log = logging.getLogger(__name__)
DATA_DIR = Path("data/prices")
PROVIDER = "twelvedata"


def _path(sym: str, root: Path) -> Path:
    return root / f"{sym.replace('/', '_')}.parquet"


def load_meta(root: Path = DATA_DIR) -> dict:
    p = root / "_meta.json"
    return json.loads(p.read_text()) if p.exists() else {}


def save_meta(meta: dict, root: Path = DATA_DIR) -> None:
    root.mkdir(parents=True, exist_ok=True)
    (root / "_meta.json").write_text(json.dumps(meta, indent=1, sort_keys=True, default=str))


def load(sym: str, root: Path = DATA_DIR) -> pd.DataFrame | None:
    p = _path(sym, root)
    return pd.read_parquet(p) if p.exists() else None


def plan(symbols, start: str, end: str, root: Path = DATA_DIR) -> list[tuple[str, str, str]]:
    """(symbol, fetch_start, fetch_end) still needed. Unavailable symbols recorded earlier are skipped."""
    meta, todo = load_meta(root), []
    for s in symbols:
        m = meta.get(s, {})
        if m.get("unavailable"):
            continue
        df = load(s, root)
        if df is None or df.empty:
            todo.append((s, start, end))
            continue
        first, last = df.index.min(), df.index.max()
        if pd.Timestamp(start) < first - pd.Timedelta(days=7) and not m.get("history_starts_later"):
            todo.append((s, start, end))  # need earlier history: refetch whole range (1 request anyway)
        elif pd.Timestamp(end) > last + pd.Timedelta(days=3):
            # Overlap 10 days so update() can detect a re-adjusted history (new split or dividend).
            todo.append((s, (last - pd.Timedelta(days=10)).strftime("%Y-%m-%d"), end))
    return todo


def _same_adjustment(old: pd.DataFrame, new: pd.DataFrame, tol: float = 1e-5) -> bool:
    j = pd.concat([old.close.rename("o"), new.close.rename("n")], axis=1, join="inner")
    return j.empty or bool(((j.o / j.n - 1).abs() <= tol).all())


def estimate_credits(todo) -> int:
    # 1 credit per request; ~252 bars per year, MAX_BARS per request.
    return sum(max(1, math.ceil((pd.Timestamp(e) - pd.Timestamp(s)).days * 252 / 365 / td.MAX_BARS)) for _, s, e in todo)


def update(symbols, start: str, end: str, max_credits: int, adjust: str = "all",
           root: Path = DATA_DIR, fetch=td.fetch_prices) -> dict:
    """Fetch missing data within a credit budget. Returns a status summary (never raises per symbol)."""
    root.mkdir(parents=True, exist_ok=True)
    todo = plan(symbols, start, end, root)
    est = estimate_credits(todo)
    log.info("cache plan: %d symbols to fetch, ~%d credits (budget %d)", len(todo), est, max_credits)
    meta = load_meta(root)
    status = {"requested": len(symbols), "to_fetch": len(todo), "estimated_credits": est,
              "fetched": [], "failed": {}, "skipped_budget": []}
    used0 = td.USAGE["credits"]
    for s, a, b in todo:
        if td.USAGE["credits"] - used0 >= max_credits:
            status["skipped_budget"].append(s)
            continue
        try:
            new = fetch(s, start=a, end=b, adjust=adjust)
        except td.TwelveDataError as e:
            msg = str(e)
            status["failed"][s] = msg
            if "no data" in msg or " 400 " in msg or " 404 " in msg:
                meta.setdefault(s, {})["unavailable"] = msg
            save_meta(meta, root)
            continue
        old = load(s, root)
        if old is not None and not _same_adjustment(old, new):
            # Vendor re-adjusted the history since the cache was written: splicing would mix two
            # adjustment bases, so replace the whole series (one extra request).
            log.info("%s: adjustment changed since last download, refetching full history", s)
            try:
                new = fetch(s, start=start, end=end, adjust=adjust)
            except td.TwelveDataError as e:
                status["failed"][s] = str(e)
                continue
            old = None
            status.setdefault("readjusted", []).append(s)
        df = new if old is None else pd.concat([old, new])
        df = df[~df.index.duplicated(keep="last")].sort_index()
        df.to_parquet(_path(s, root))
        m = meta.setdefault(s, {})
        m.update(provider=PROVIDER, adjust=adjust, first=str(df.index.min().date()),
                 last=str(df.index.max().date()), rows=len(df),
                 fetched_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                 history_starts_later=df.index.min() > pd.Timestamp(start) + pd.Timedelta(days=7))
        m.pop("unavailable", None)
        save_meta(meta, root)
        status["fetched"].append(s)
    status["credits_used"] = td.USAGE["credits"] - used0
    return status


def panel(symbols, field: str = "close", root: Path = DATA_DIR) -> pd.DataFrame:
    """Date x symbol panel of one field from the cache; missing symbols are omitted, gaps left as NaN."""
    cols = {}
    for s in symbols:
        df = load(s, root)
        if df is not None and field in df:
            cols[s] = df[field]
    return pd.DataFrame(cols).sort_index()
