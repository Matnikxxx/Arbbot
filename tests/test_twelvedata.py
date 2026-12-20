import io
import json

import pytest

from arbbot import twelvedata as td


def fake(payload):
    seen = []

    def _open(req, timeout):
        seen.append(req)
        return io.StringIO(json.dumps(payload))

    return _open, seen


def rows(*closes):
    return {"status": "ok", "values": [
        {"datetime": f"2024-01-0{i+1}", "open": "1", "high": "1", "low": "1", "close": str(c), "volume": "1"}
        for i, c in enumerate(closes)]}


def test_missing_key(monkeypatch):
    monkeypatch.delenv(td.ENV_VAR, raising=False)
    with pytest.raises(td.TwelveDataError, match="not set"):
        td.fetch_prices("AAPL", _open=fake(rows(1))[0])


def test_key_in_header_not_url(monkeypatch):
    monkeypatch.setenv(td.ENV_VAR, "SECRET123")
    _open, seen = fake(rows(1, 2))
    df = td.fetch_prices("AAPL", _open=_open)
    assert "SECRET123" not in seen[0].full_url
    assert seen[0].get_header("Authorization") == "apikey SECRET123"
    assert list(df["close"]) == [1.0, 2.0]


def test_api_error_hides_key(monkeypatch):
    monkeypatch.setenv(td.ENV_VAR, "SECRET123")
    _open, _ = fake({"status": "error", "code": 401, "message": "bad key"})
    with pytest.raises(td.TwelveDataError) as e:
        td.fetch_prices("AAPL", _open=_open)
    assert "SECRET123" not in str(e.value)


def test_closes_aligned(monkeypatch):
    monkeypatch.setenv(td.ENV_VAR, "k")
    _open, _ = fake(rows(1, 2, 3))
    out = td.fetch_closes(["A", "B"], _open=_open)
    assert list(out.columns) == ["A", "B"] and len(out) == 3


def test_daily_credit_limit_fails_fast(monkeypatch):
    monkeypatch.setenv(td.ENV_VAR, "k")
    _open, seen = fake({"status": "error", "code": 429, "message": "You have run out of API credits for the day."})
    with pytest.raises(td.TwelveDataError, match="daily API credits"):
        td.fetch_prices("EUR/USD", _open=_open)
    assert len(seen) == 1   # no retries
