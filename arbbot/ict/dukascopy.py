"""Dukascopy historical 1-minute candles (BID and ASK) with a polite, cached downloader.

Feed: https://datafeed.dukascopy.com/datafeed/{SYMBOL}/{YYYY}/{MM0}/{DD}/{SIDE}_candles_min_1.bi5
(MM0 is the zero-based month). Each file is LZMA-compressed, one UTC day, 24-byte big-endian
records: seconds-from-midnight (uint32), open, close, low, high (uint32, price * divisor),
volume (float32).

Assumptions and limits (see research/ICT/MARKETS.md):
- One broker's CFD quote stream, not an exchange tape. Highs and lows are feed-specific.
- The price divisor per symbol is configured, then checked against a plausible price range.
- Licence terms were not verified in this session; raw files stay under data/ (git-ignored).
- The server rate-limits (HTTP 429). The downloader waits between requests and backs off on
  429; it never disguises itself.
"""
from __future__ import annotations

import lzma
import struct
import time
import urllib.error
import urllib.request
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

BASE = "https://datafeed.dukascopy.com/datafeed"
REC = struct.Struct(">5If")


def url(symbol: str, day: date, side: str) -> str:
    return f"{BASE}/{symbol}/{day.year}/{day.month - 1:02d}/{day.day:02d}/{side}_candles_min_1.bi5"


def decode(raw: bytes, day: date, divisor: float) -> pd.DataFrame:
    """Decode one day's file into a UTC-indexed OHLCV frame (empty if no data)."""
    cols = ["open", "high", "low", "close", "volume"]
    if not raw:
        return pd.DataFrame(columns=cols, index=pd.DatetimeIndex([], tz="UTC"))
    data = lzma.decompress(raw)
    n = len(data) // REC.size
    arr = np.array([REC.unpack_from(data, i * REC.size) for i in range(n)], dtype="float64")
    t0 = pd.Timestamp(day, tz="UTC")
    idx = t0 + pd.to_timedelta(arr[:, 0].astype("int64"), unit="s")
    df = pd.DataFrame({"open": arr[:, 1], "close": arr[:, 2], "low": arr[:, 3], "high": arr[:, 4]},
                      index=idx) / divisor
    df["volume"] = arr[:, 5]
    return df[cols]


def _fetch(u: str, pause: float, max_tries: int = 8) -> bytes:
    """GET with a fixed pause before each request and exponential backoff on 429/5xx/timeouts.
    A 404 means no file for that day and returns b''."""
    wait, empties = pause, 0
    for _ in range(max_tries):
        time.sleep(wait)
        try:
            with urllib.request.urlopen(u, timeout=60) as r:
                body = r.read()
            # An empty 200 may be a throttled reply; retry twice before accepting it as 'no data'.
            if body or empties >= 2:
                return body
            empties += 1
            wait = min(wait * 2 + 5, 600)
            continue
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return b""
            if e.code != 429 and e.code < 500:
                raise
            ra = e.headers.get("Retry-After")
            wait = float(ra) if ra and ra.isdigit() else min(wait * 2 + 5, 600)
        except (urllib.error.URLError, TimeoutError):
            wait = min(wait * 2 + 5, 600)
    raise RuntimeError(f"giving up after {max_tries} tries: {u}")


def download(symbol: str, start: date, end: date, cache: Path, pause: float = 2.0,
             sides=("BID", "ASK"), log=print) -> None:
    """Cache raw daily files under cache/symbol/side/YYYY-MM-DD.bi5 (an empty file marks 'no data').
    Saturdays are skipped (markets closed); existing files are not re-fetched."""
    d, n = start, 0
    while d <= end:
        if d.weekday() != 5:
            for side in sides:
                p = cache / symbol / side / f"{d.isoformat()}.bi5"
                if not p.exists():
                    p.parent.mkdir(parents=True, exist_ok=True)
                    raw = _fetch(url(symbol, d, side), pause)
                    tmp = p.with_suffix(".part")
                    tmp.write_bytes(raw)
                    tmp.replace(p)
                    n += 1
                    if n % 50 == 0:
                        log(f"{symbol} {side} {d} ({n} files fetched)")
        d += timedelta(days=1)


def load(symbol: str, start: date, end: date, cache: Path, divisor: float,
         price_range: tuple[float, float]) -> pd.DataFrame:
    """Load cached BID and ASK candles into one frame: BID OHLC plus 'spread' (ASK close - BID close).
    Raises if prices fall outside price_range (catches a wrong divisor)."""
    frames = {}
    for side in ("BID", "ASK"):
        parts, d = [], start
        while d <= end:
            p = cache / symbol / side / f"{d.isoformat()}.bi5"
            if p.exists():
                parts.append(decode(p.read_bytes(), d, divisor))
            d += timedelta(days=1)
        parts = [x for x in parts if len(x)]
        frames[side] = pd.concat(parts) if parts else pd.DataFrame()
    bid, ask = frames["BID"], frames["ASK"]
    if bid.empty:
        raise RuntimeError(f"no cached data for {symbol} {start}..{end}")
    med = float(bid["close"].median())
    if not price_range[0] <= med <= price_range[1]:
        raise ValueError(f"{symbol}: median price {med} outside {price_range}; check the divisor")
    out = bid[~bid.index.duplicated()].sort_index()
    out["spread"] = (ask["close"].reindex(out.index) - out["close"]).clip(lower=0)
    # Flat zero-volume candles are minutes with no quotes (assumed filler); drop them.
    filler = (out["volume"] == 0) & (out["high"] == out["low"])
    return out[~filler]
