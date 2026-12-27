"""HistData.com free 1-minute ASCII bars (one zip per past year), cached under data/.

Download method follows the open-source `histdata` package (PyPI, v1.1, api.py): GET the year page
to read the hidden form token `tk`, then POST it to /get.php with the page as Referer.

Assumptions and limits (see research/ICT/MARKETS.md):
- Rows are `YYYYMMDD HHMMSS;open;high;low;close;volume`. HistData is commonly quoted as fixed EST
  (UTC-5, no DST), but for NSXUSD that is wrong: under fixed EST the 09:30 cash-open spike sat at
  10:30 NY in summer (first run, 2026-12-15). Timestamps are read as NY local time with DST, which
  puts the spike at 09:30 in both seasons (from 2019 the clock changes on European dates, see parse). Correction from a data check, not tuning; run_test
  still reports both probes.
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
from datetime import date
from pathlib import Path

import pandas as pd

PAGE = "https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/{pair}/{year}"
GET = "https://www.histdata.com/get.php"


def _name(k) -> str:
    """Cache/file key: a past year (int) or a current-year month ((year, month))."""
    return str(k) if isinstance(k, int) else f"{k[0]}{k[1]:02d}"


def download(pair: str, keys: list, cache: Path, pause: float = 5.0, log=print) -> None:
    """Fetch one zip per key not yet cached: whole past years (int), or months of the current
    year ((year, month)), which HistData serves only per month."""
    for k in keys:
        y = _name(k)
        p = cache / pair / f"{y}.zip"
        today = date.today()
        recent = not isinstance(k, int) and today.year * 12 + today.month - (k[0] * 12 + k[1]) <= 1
        if p.exists() and not recent:   # this and last month's files may still be growing: refetch
            continue
        page = PAGE.format(pair=pair.lower(), year=k if isinstance(k, int) else f"{k[0]}/{k[1]}")
        time.sleep(pause)
        html = urllib.request.urlopen(page, timeout=60).read().decode("utf-8", "replace")
        m = re.search(r'id="tk"[^>]*value="([^"]+)"', html) or re.search(r'value="([^"]+)"[^>]*id="tk"', html)
        if not m:
            if recent:   # the current month may not be published yet
                log(f"{pair} {y}: not published, skipped")
                continue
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
    # NY local time with daylight saving: the 09:30 cash-open spike sits at 09:30 in winter and summer
    # under this reading (a fixed-EST reading put it at 10:30 in summer). DST-change hours are dropped.
    # From 2019 the feed changes its clocks on European dates (London minus five hours): all 19 markets close one hour
    # early in the weeks when US and European clocks differ, and none do before 2019 (checked 2026-12-27).
    ny = t.dt.tz_localize("America/New_York", ambiguous="NaT", nonexistent="NaT").dt.tz_convert("UTC")
    ldn = (t + pd.Timedelta(hours=5)).dt.tz_localize("Europe/London", ambiguous="NaT", nonexistent="NaT").dt.tz_convert("UTC")
    df.index = pd.DatetimeIndex(ldn.where(t.dt.year >= 2019, ny))
    return df[df.index.notna()]


def load(pair: str, keys: list, cache: Path, spread: float, price_range: tuple[float, float]) -> pd.DataFrame:
    parts = []
    for k in keys:
        f = cache / pair / f"{_name(k)}.zip"
        if not f.exists() and not isinstance(k, int):
            continue   # shortcut: an unpublished month is skipped; the report's last-bar time shows the gap
        with zipfile.ZipFile(f) as z:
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
        if not sel.any():
            out[name] = None
            continue
        top = int(move[sel].groupby(m[sel]).mean().idxmax())
        out[name] = f"{top // 60:02d}:{top % 60:02d}"
    return out
