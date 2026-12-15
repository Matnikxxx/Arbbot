"""HistData.com free 1-minute ASCII bars (one zip per past year), cached under data/.

Download method follows the open-source `histdata` package (PyPI, v1.1, api.py): GET the year page
to read the hidden form token `tk`, then POST it to /get.php with the page as Referer.

Assumptions and limits (see research/ICT/MARKETS.md):
- Rows are `YYYYMMDD HHMMSS;open;high;low;close;volume`, timestamps in fixed EST (UTC-5, no
  daylight saving) as HistData's documentation is commonly quoted. Not verified from the site in
  this session; run_test reports a session-break probe that would expose a wrong assumption.
- One broker feed, quote side not stated (assumed bid); no ask prices, so the spread is an
  assumed constant from the config, not a measurement. Licence terms not verified; raw files
  stay under data/ (git-ignored).
"""
from __future__ import annotations

import io
import re
import time
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

PAGE = "https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/{pair}/{year}"
GET = "https://www.histdata.com/get.php"


def download(pair: str, years: list[int], cache: Path, pause: float = 5.0, log=print) -> None:
    """Fetch DAT_ASCII_{PAIR}_M1_{YEAR}.zip for each past year not yet cached."""
    for y in years:
        p = cache / pair / f"{y}.zip"
        if p.exists():
            continue
        page = PAGE.format(pair=pair.lower(), year=y)
        time.sleep(pause)
        html = urllib.request.urlopen(page, timeout=60).read().decode("utf-8", "replace")
        m = re.search(r'id="tk"[^>]*value="([^"]+)"', html) or re.search(r'value="([^"]+)"[^>]*id="tk"', html)
        if not m:
            raise RuntimeError(f"no download token on {page}")
        form = urllib.parse.urlencode({"tk": m.group(1), "date": str(y), "datemonth": str(y),
                                       "platform": "ASCII", "timeframe": "M1", "fxpair": pair.upper()}).encode()
        req = urllib.request.Request(GET, data=form, headers={"Referer": page, "Origin": "https://www.histdata.com",
                                                             "Content-Type": "application/x-www-form-urlencoded"})
        time.sleep(pause)
        raw = urllib.request.urlopen(req, timeout=300).read()
        if not zipfile.is_zipfile(io.BytesIO(raw)):
            raise RuntimeError(f"{pair} {y}: reply is not a zip ({len(raw)} bytes)")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.with_suffix(".part").write_bytes(raw)
        p.with_suffix(".part").replace(p)
        log(f"{pair} {y}: {len(raw)} bytes")


def parse(raw_csv: bytes) -> pd.DataFrame:
    """Parse one HistData ASCII M1 csv into a UTC-indexed OHLCV frame."""
    df = pd.read_csv(io.BytesIO(raw_csv), sep=";", header=None,
                     names=["ts", "open", "high", "low", "close", "volume"])
    t = pd.to_datetime(df.pop("ts"), format="%Y%m%d %H%M%S")
    df.index = (t + pd.Timedelta(hours=5)).dt.tz_localize("UTC")   # fixed EST (UTC-5) -> UTC
    return df


def load(pair: str, years: list[int], cache: Path, spread: float, price_range: tuple[float, float]) -> pd.DataFrame:
    parts = []
    for y in years:
        with zipfile.ZipFile(cache / pair / f"{y}.zip") as z:
            name = next(n for n in z.namelist() if n.lower().endswith(".csv"))
            parts.append(parse(z.read(name)))
    df = pd.concat(parts).sort_index()
    df = df[~df.index.duplicated()]
    med = float(df["close"].median())
    if not price_range[0] <= med <= price_range[1]:
        raise ValueError(f"{pair}: median price {med} outside {price_range}")
    df["spread"] = float(spread)   # assumed constant (config), not measured
    return df


def session_break_probe(df: pd.DataFrame) -> dict:
    """Minute of NY day with the fewest bars, winter vs summer. Index futures/CFDs pause around
    17:00 NY all year; if the timezone assumption is right both seasons show ~17:00."""
    ny = df.index.tz_convert("America/New_York")
    out = {}
    for name, months in (("winter", [1, 2, 12]), ("summer", [6, 7, 8])):
        sel = ny[ny.month.isin(months)]
        counts = pd.Series(sel.hour * 60 + sel.minute).value_counts().reindex(range(1440), fill_value=0)
        low = int(counts.idxmin())
        out[name] = f"{low // 60:02d}:{low % 60:02d}"
    return out


def open_spike_probe(df: pd.DataFrame) -> dict:
    """NY minute (08:00-11:00) with the largest mean absolute 1-minute move, winter vs summer.
    The US cash open makes this 09:30 NY in both seasons if timestamps are converted correctly."""
    ny = df.index.tz_convert("America/New_York")
    m = pd.Series(ny.hour * 60 + ny.minute, index=df.index)
    move = (df["close"] - df["open"]).abs()
    out = {}
    for name, months in (("winter", [1, 2, 12]), ("summer", [6, 7, 8])):
        sel = ny.month.isin(months) & (m >= 480).to_numpy() & (m < 660).to_numpy()
        top = int(move[sel].groupby(m[sel]).mean().idxmax())
        out[name] = f"{top // 60:02d}:{top % 60:02d}"
    return out
