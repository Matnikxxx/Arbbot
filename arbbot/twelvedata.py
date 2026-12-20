"""Twelve Data client. Key comes only from env TWELVE_DATA_API_KEY and is sent in a header.

Plan limits are not assumed unlimited: requests are throttled to TWELVE_DATA_CREDITS_PER_MIN
(default 8, the Basic plan) and every call is counted in USAGE so runs can report API consumption.
"""
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

import pandas as pd

BASE = "https://api.twelvedata.com"
ENV_VAR = "TWELVE_DATA_API_KEY"
MAX_BARS = 5000  # Twelve Data outputsize ceiling per request

# Credits used in this process (1 per time_series symbol request on the documented pricing).
USAGE = {"requests": 0, "credits": 0, "errors": 0, "retries": 0}
_last_call = [0.0]


class TwelveDataError(RuntimeError):
    pass


def _key():
    key = os.environ.get(ENV_VAR, "").strip()
    if not key:
        raise TwelveDataError(f"{ENV_VAR} is not set")
    return key


def _min_interval():
    if "TWELVE_DATA_MIN_INTERVAL" in os.environ:
        return float(os.environ["TWELVE_DATA_MIN_INTERVAL"])
    return 60.0 / float(os.environ.get("TWELVE_DATA_CREDITS_PER_MIN", "8"))


def _throttle():
    wait = _last_call[0] + _min_interval() - time.monotonic()
    if wait > 0:
        time.sleep(wait)
    _last_call[0] = time.monotonic()


def _get(path, params, retries=4, _open=urllib.request.urlopen, credits=1):
    url = f"{BASE}/{path}?{urllib.parse.urlencode(params)}"
    # Key goes in a header, never the URL, so it cannot leak via URLs in logs or errors.
    req = urllib.request.Request(url, headers={"Authorization": f"apikey {_key()}"})
    for attempt in range(retries + 1):
        _throttle()
        USAGE["requests"] += 1
        try:
            with _open(req, timeout=30) as r:
                body = json.load(r)
        except urllib.error.HTTPError as e:
            body = {"status": "error", "code": e.code, "message": e.reason}
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            body = {"status": "error", "code": 599, "message": type(e).__name__}
        # Twelve Data reports most errors as HTTP 200 with a JSON status.
        if body.get("status") == "error":
            code = body.get("code")
            if "for the day" in str(body.get("message", "")):   # daily credits gone: retrying cannot help
                USAGE["errors"] += 1
                raise TwelveDataError(f"{path}: daily API credits exhausted")
            if code in (429, 500, 502, 503, 504, 599) and attempt < retries:
                USAGE["retries"] += 1
                # 429: per-minute window; wait for it to reset. Others: exponential backoff.
                time.sleep(61 if code == 429 else min(2 ** attempt * 2, 60))
                continue
            USAGE["errors"] += 1
            raise TwelveDataError(f"{path} {params.get('symbol', '')}: {code} {body.get('message')}")
        USAGE["credits"] += credits
        return body


def fetch_prices(symbol, start=None, end=None, interval="1day", adjust="all", _open=urllib.request.urlopen, timezone=None):
    """OHLCV DataFrame for one symbol, ascending, DatetimeIndex.

    `adjust` is passed to Twelve Data unchanged (all | splits | dividends | none; vendor default
    is splits). What "all" includes is checked empirically by arbbot.quality.probe_adjustment.
    Pages backwards by end_date when the range exceeds MAX_BARS. `timezone` (IANA name) is passed to
    the vendor when given; otherwise times are in the exchange's zone (vendor default).
    """
    frames = []
    cur_end = end
    while True:
        params = {"symbol": symbol, "interval": interval, "outputsize": MAX_BARS, "order": "asc", "adjust": adjust}
        if timezone:
            params["timezone"] = timezone
        if start:
            params["start_date"] = start
        if cur_end:
            params["end_date"] = cur_end
        values = _get("time_series", params, _open=_open).get("values", [])
        df = pd.DataFrame(values)
        if df.empty:
            break
        df.index = pd.to_datetime(df.pop("datetime"))
        frames.append(df.astype(float))
        if len(df) < MAX_BARS or not start:
            break
        cur_end = (df.index.min() - pd.Timedelta(days=1)).strftime("%Y-%m-%d")
    if not frames:
        raise TwelveDataError(f"no data for {symbol}")
    out = pd.concat(frames).sort_index()
    return out[~out.index.duplicated(keep="last")]


def fetch_closes(symbols, start=None, end=None, interval="1day", _open=urllib.request.urlopen):
    """Aligned close-price panel (rows=dates, cols=symbols). Rows with any missing symbol are dropped."""
    cols = {s: fetch_prices(s, start, end, interval, _open=_open)["close"] for s in symbols}
    return pd.DataFrame(cols).dropna()


def list_stocks(exchange, country="United States", _open=urllib.request.urlopen):
    """Current listings on an exchange (NASDAQ, NYSE). Current only: not point-in-time membership."""
    body = _get("stocks", {"exchange": exchange, "country": country}, _open=_open)
    return pd.DataFrame(body.get("data", []))


def api_usage(_open=urllib.request.urlopen):
    """Vendor-reported usage for the key's plan (current_usage, plan_limit)."""
    return _get("api_usage", {}, _open=_open, credits=0)
