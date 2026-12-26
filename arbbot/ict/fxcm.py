"""FXCM public 1-minute candles (bid and ask), weekly files, no key.

URL: https://candledata.fxcorporate.com/m1/{PAIR}/{year}/{week}.csv.gz (probe 2026-12-20: 2022-2026 served,
the current week 404). Columns: DateTime (UTC, %m/%d/%Y %H:%M:%S.%f), Bid/Ask Open/High/Low/Close.
Prices used here are bid/ask mid; the spread column is the measured AskClose - BidClose per minute.
Licence not verified: files are cached under data/ (gitignored) and never committed.
"""
from __future__ import annotations

import io
import time
import urllib.error
import urllib.request
import zlib
from pathlib import Path

import pandas as pd

URL = "https://candledata.fxcorporate.com/m1/{pair}/{year}/{week}.csv.gz"
UA = "arbbot-research/1.0 (forex backtest)"


def download(pair: str, years: list[int], cache: Path, pause: float = 1.0, log=print) -> None:
    cache.mkdir(parents=True, exist_ok=True)
    for y in years:
        for w in range(1, 54):
            f = cache / f"{pair}_{y}_{w:02d}.csv.gz"
            if f.exists():
                continue
            req = urllib.request.Request(URL.format(pair=pair, year=y, week=w), headers={"User-Agent": UA})
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    f.write_bytes(r.read())
            except urllib.error.HTTPError as e:
                if e.code != 404:   # 404 = week not published (or no week 53)
                    log(f"{pair} {y}-{w}: HTTP {e.code}")
            time.sleep(pause)


def parse(raw_gz: bytes) -> pd.DataFrame:
    df = pd.read_csv(io.BytesIO(raw_gz), compression="gzip")
    idx = pd.to_datetime(df["DateTime"], format="%m/%d/%Y %H:%M:%S.%f", utc=True)
    out = pd.DataFrame({k: (df[f"Bid{k.title()}"] + df[f"Ask{k.title()}"]) / 2 for k in ("open", "high", "low", "close")})
    out["spread"] = (df["AskClose"] - df["BidClose"]).clip(lower=0)
    out.index = pd.DatetimeIndex(idx)
    return out


def load(pair: str, start: str, end: str, cache: Path, price_range: tuple[float, float]) -> pd.DataFrame:
    a, b = pd.Timestamp(start, tz="UTC"), pd.Timestamp(end, tz="UTC") + pd.Timedelta(days=1)
    parts = []
    for f in sorted(cache.glob(f"{pair}_*.csv.gz")):
        if a.year - 1 <= int(f.name.split("_")[1]) <= b.year:
            try:
                parts.append(parse(f.read_bytes()))
            except (pd.errors.EmptyDataError, EOFError, OSError, zlib.error):   # empty, cut off or corrupt: treated as missing
                print(f"{f.name}: unreadable file, week missing")
    if not parts:
        raise RuntimeError(f"{pair}: no FXCM files in {cache}")
    df = pd.concat(parts).sort_index()
    df = df[~df.index.duplicated()]
    df = df[(df.index >= a) & (df.index < b)]
    med = float(df["close"].median())
    if not price_range[0] <= med <= price_range[1]:
        raise ValueError(f"{pair}: median price {med} outside {price_range}")
    return df
