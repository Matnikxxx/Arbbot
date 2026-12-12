"""Alpaca market-data client for cross-provider validation only.

READ-ONLY. This module calls only the market-data host and has no order, account or position
functions. Do not add any. Keys come from env ALPACA_API_KEY_ID / ALPACA_API_SECRET_KEY.

Feed matters: `iex` (free) is a single venue (IEX) and is not the consolidated tape; `sip` is
consolidated and needs a paid data subscription. IEX daily bars can differ from consolidated
closes and volumes, so comparisons report the feed and are a consistency check, not ground truth.
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request

import numpy as np
import pandas as pd

DATA_BASE = "https://data.alpaca.markets/v2"
KEY_ENV, SECRET_ENV = "ALPACA_API_KEY_ID", "ALPACA_API_SECRET_KEY"


class AlpacaDataError(RuntimeError):
    pass


def available() -> bool:
    return bool(os.environ.get(KEY_ENV) and os.environ.get(SECRET_ENV))


def daily_bars(symbol, start, end, feed="iex", adjustment="all", _open=urllib.request.urlopen) -> pd.DataFrame:
    if not available():
        raise AlpacaDataError("Alpaca keys not set")
    rows, token = [], None
    while True:
        q = {"timeframe": "1Day", "start": start, "end": end, "feed": feed, "adjustment": adjustment, "limit": 10000}
        if token:
            q["page_token"] = token
        req = urllib.request.Request(f"{DATA_BASE}/stocks/{urllib.parse.quote(symbol)}/bars?{urllib.parse.urlencode(q)}",
                                     headers={"APCA-API-KEY-ID": os.environ[KEY_ENV],
                                              "APCA-API-SECRET-KEY": os.environ[SECRET_ENV]})
        try:
            with _open(req, timeout=30) as r:
                body = json.load(r)
        except urllib.error.HTTPError as e:
            raise AlpacaDataError(f"{symbol}: HTTP {e.code}") from None
        rows += body.get("bars") or []
        token = body.get("next_page_token")
        if not token:
            break
    if not rows:
        raise AlpacaDataError(f"{symbol}: no bars")
    df = pd.DataFrame(rows)
    df.index = pd.to_datetime(df.pop("t")).dt.tz_localize(None).dt.normalize()
    return df.rename(columns={"o": "open", "h": "high", "l": "low", "c": "close", "v": "volume"})[
        ["open", "high", "low", "close", "volume"]]


def compare(td_df: pd.DataFrame, al_df: pd.DataFrame, feed: str) -> dict:
    """Close-price agreement between providers, in basis points."""
    j = pd.concat([td_df.close.rename("td"), al_df.close.rename("al")], axis=1).dropna()
    if j.empty:
        return {"feed": feed, "overlap_rows": 0}
    d = (j.al / j.td - 1) * 1e4
    return {"feed": feed, "overlap_rows": int(len(j)), "median_abs_bps": float(d.abs().median()),
            "p99_abs_bps": float(np.percentile(d.abs(), 99)), "max_abs_bps": float(d.abs().max()),
            "days_over_50bps": int((d.abs() > 50).sum()),
            "only_twelvedata": int(td_df.index.difference(al_df.index).size),
            "only_alpaca": int(al_df.index.difference(td_df.index).size)}
