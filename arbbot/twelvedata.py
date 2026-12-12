"""Twelve Data historical prices. Key comes only from env TWELVE_DATA_API_KEY."""
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

import pandas as pd

BASE = "https://api.twelvedata.com"
ENV_VAR = "TWELVE_DATA_API_KEY"


class TwelveDataError(RuntimeError):
    pass


def _key():
    key = os.environ.get(ENV_VAR, "").strip()
    if not key:
        raise TwelveDataError(f"{ENV_VAR} is not set")
    return key


def _get(path, params, retries=3, _open=urllib.request.urlopen):
    url = f"{BASE}/{path}?{urllib.parse.urlencode(params)}"
    # Key goes in a header, never the URL, so it cannot leak via URLs in logs or errors.
    req = urllib.request.Request(url, headers={"Authorization": f"apikey {_key()}"})
    for attempt in range(retries + 1):
        try:
            with _open(req, timeout=30) as r:
                body = json.load(r)
        except urllib.error.HTTPError as e:
            body = {"status": "error", "code": e.code, "message": e.reason}
        # Twelve Data reports most errors as HTTP 200 with a JSON status.
        if body.get("status") == "error":
            if body.get("code") == 429 and attempt < retries:
                time.sleep(61)  # free tier: 8 credits/min; wait for the window to reset
                continue
            raise TwelveDataError(f"{path} {params.get('symbol', '')}: {body.get('code')} {body.get('message')}")
        return body


def fetch_prices(symbol, start=None, end=None, interval="1day", _open=urllib.request.urlopen):
    """OHLCV DataFrame for one symbol, ascending, DatetimeIndex. Prices are split-adjusted."""
    params = {"symbol": symbol, "interval": interval, "outputsize": 5000, "order": "asc", "adjust": "all"}
    if start:
        params["start_date"] = start
    if end:
        params["end_date"] = end
    values = _get("time_series", params, _open=_open).get("values", [])
    df = pd.DataFrame(values)
    if df.empty:
        raise TwelveDataError(f"no data for {symbol}")
    df.index = pd.to_datetime(df.pop("datetime"))
    return df.astype(float).sort_index()


def fetch_closes(symbols, start=None, end=None, interval="1day", _open=urllib.request.urlopen):
    """Aligned close-price panel (rows=dates, cols=symbols) for pairs / stat-arb work.

    Rows with any missing symbol are dropped so every series shares the same dates.
    shortcut: >5000 bars per symbol is truncated, page by end_date when needed.
    """
    cols = {s: fetch_prices(s, start, end, interval, _open)["close"] for s in symbols}
    return pd.DataFrame(cols).dropna()
