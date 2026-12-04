from pathlib import Path

import pandas as pd
import pytest

from scripts import build_seasonality_site as builder


class FakeTicker:
    def __init__(self, symbol, responses, calls):
        self.symbol = symbol
        self.responses = responses
        self.calls = calls

    def history(self, **kwargs):
        self.calls.append((self.symbol, kwargs))
        return self.responses.pop(0)


def history_frame(dates, closes):
    return pd.DataFrame(
        {
            "Open": closes,
            "High": closes,
            "Low": closes,
            "Close": closes,
            "Volume": [100] * len(closes),
        },
        index=pd.DatetimeIndex(dates, name="Date"),
    )


def test_initial_download_fetches_full_history_and_persists(tmp_path, monkeypatch):
    cache = tmp_path / "history"
    monkeypatch.setattr(builder, "HISTORY_DIR", cache)
    calls = []
    responses = [history_frame(["2024-01-02", "2024-01-03"], [10, 11])]
    monkeypatch.setattr(builder.yf, "Ticker", lambda symbol: FakeTicker(symbol, responses, calls))

    item = {"ticker": "TEST", "symbol": "TEST.DE"}
    result, mode = builder.update_history(item)

    assert mode == "initial_full_history"
    assert calls == [("TEST.DE", {"period": "max", "interval": "1d", "auto_adjust": True, "actions": False})]
    assert list(result["Close"]) == [10, 11]
    assert (cache / "TEST_daily.csv").exists()
    assert (cache / "TEST_metadata.json").exists()


def cache_frame(dates, closes):
    return builder.normalize_history(history_frame(dates, closes))


def cache_metadata(path, symbol="TEST.DE"):
    path.write_text(
        __import__("json").dumps({
            "ticker": "TEST",
            "provider_symbol": symbol,
            "last_full_refresh": builder.datetime.now(builder.timezone.utc).isoformat(),
            "last_updated": builder.datetime.now(builder.timezone.utc).isoformat(),
        }),
        encoding="utf-8",
    )


def test_incremental_fetch_overlaps_ten_days_and_deduplicates(tmp_path, monkeypatch):
    cache = tmp_path / "history"
    monkeypatch.setattr(builder, "HISTORY_DIR", cache)
    cache.mkdir()
    cache_frame(["2024-01-01", "2024-01-15"], [10, 15]).to_csv(cache / "TEST_daily.csv", index=False)
    cache_metadata(cache / "TEST_metadata.json")

    calls = []
    responses = [history_frame(["2024-01-05", "2024-01-15", "2024-01-16"], [12, 16, 17])]
    monkeypatch.setattr(builder.yf, "Ticker", lambda symbol: FakeTicker(symbol, responses, calls))

    result, mode = builder.update_history({"ticker": "TEST", "symbol": "TEST.DE"})

    assert mode == "incremental"
    assert calls[0][1]["start"] == "2024-01-05"
    assert result["Date"].tolist() == ["2024-01-01", "2024-01-05", "2024-01-15", "2024-01-16"]
    assert result.loc[result["Date"] == "2024-01-15", "Close"].iloc[0] == 16


def test_empty_incremental_response_does_not_overwrite_cache(tmp_path, monkeypatch):
    cache = tmp_path / "history"
    monkeypatch.setattr(builder, "HISTORY_DIR", cache)
    cache.mkdir()
    original = cache_frame(["2024-01-01", "2024-01-15"], [10, 15])
    original.to_csv(cache / "TEST_daily.csv", index=False)
    cache_metadata(cache / "TEST_metadata.json")

    calls = []
    responses = [pd.DataFrame(), pd.DataFrame(), pd.DataFrame()]
    monkeypatch.setattr(builder.yf, "Ticker", lambda symbol: FakeTicker(symbol, responses, calls))

    result, mode = builder.update_history({"ticker": "TEST", "symbol": "TEST.DE"})

    assert mode == "no_new_data"
    assert result["Close"].tolist() == [10, 15]
    saved = pd.read_csv(cache / "TEST_daily.csv")
    assert saved["Close"].tolist() == [10, 15]


def test_configured_universe_has_30_candidates_and_yahoo_symbols():
    items = builder.configured()

    assert len(items) == 30
    assert all(item["ticker"] and item["name"] and item["symbol"] for item in items)
    assert len({item["ticker"] for item in items}) == 30
    assert sum(item["mapping_verified"] for item in items) == 4
    assert any(item["ticker"] == "Japan" and item["group"] == "Country" for item in items)


def test_fetch_history_retries_transient_errors(monkeypatch):
    calls = []

    class RetryTicker:
        def history(self, **kwargs):
            calls.append(kwargs)
            if len(calls) < 3:
                raise RuntimeError("temporary network failure")
            return history_frame(["2024-01-02"], [10])

    monkeypatch.setattr(builder.yf, "Ticker", lambda symbol: RetryTicker())
    monkeypatch.setattr(builder.time, "sleep", lambda _: None)

    result = builder.fetch_history("TEST.DE", period="max")

    assert len(calls) == 3
    assert not result.empty


def make_payload(valid_count=builder.MIN_VALID_ETFS):
    etfs = [{"ticker": f"ETF{i}", "months": [None] * 12} for i in range(30)]
    audit = [{"ticker": f"ETF{i}", "status": "OK" if i < valid_count else "ERROR"} for i in range(30)]
    return {"etfs": etfs, "audit": audit, "scanner": {f"ETF{i}": {"scanner_status": "READY", "score": 50} for i in range(valid_count)}}


def test_validate_payload_accepts_complete_universe_and_minimum_valid_count():
    builder.validate_payload(make_payload(), expected_count=30)


def test_validate_payload_rejects_no_usable_series():
    with pytest.raises(RuntimeError, match="only 0 usable series"):
        builder.validate_payload(make_payload(valid_count=0), expected_count=30)


def test_validate_payload_rejects_missing_months():
    payload = make_payload()
    payload["etfs"][0]["months"] = [None] * 11
    with pytest.raises(RuntimeError, match="12 monthly rows"):
        builder.validate_payload(payload, expected_count=30)


def test_cache_rejects_provider_symbol_change(tmp_path, monkeypatch):
    cache = tmp_path / "history"
    monkeypatch.setattr(builder, "HISTORY_DIR", cache)
    cache.mkdir()
    cache_frame(["2024-01-01", "2024-01-15"], [10, 15]).to_csv(cache / "TEST_daily.csv", index=False)
    cache_metadata(cache / "TEST_metadata.json", symbol="OLD.DE")

    with pytest.raises(RuntimeError, match="Cache identity mismatch"):
        builder.update_history({"ticker": "TEST", "symbol": "TEST.DE"})


def test_cache_triggers_periodic_full_refresh(tmp_path, monkeypatch):
    cache = tmp_path / "history"
    monkeypatch.setattr(builder, "HISTORY_DIR", cache)
    cache.mkdir()
    cache_frame(["2024-01-01", "2024-01-15"], [10, 15]).to_csv(cache / "TEST_daily.csv", index=False)
    metadata = {
        "ticker": "TEST",
        "provider_symbol": "TEST.DE",
        "last_full_refresh": (builder.datetime.now(builder.timezone.utc) - builder.timedelta(days=100)).isoformat(),
        "last_updated": "2024-01-15",
    }
    (cache / "TEST_metadata.json").write_text(__import__("json").dumps(metadata), encoding="utf-8")

    calls = []
    responses = [history_frame(["2024-01-01", "2024-01-15", "2024-01-16"], [10, 15, 17])]
    monkeypatch.setattr(builder.yf, "Ticker", lambda symbol: FakeTicker(symbol, responses, calls))

    result, mode = builder.update_history({"ticker": "TEST", "symbol": "TEST.DE"})

    assert mode == "periodic_full_refresh"
    assert calls[0][1]["period"] == "max"
    assert result["Date"].tolist() == ["2024-01-01", "2024-01-15", "2024-01-16"]


def test_cache_without_metadata_is_rejected(tmp_path, monkeypatch):
    cache = tmp_path / "history"
    monkeypatch.setattr(builder, "HISTORY_DIR", cache)
    cache.mkdir()
    cache_frame(["2024-01-01", "2024-01-15"], [10, 15]).to_csv(cache / "TEST_daily.csv", index=False)

    with pytest.raises(RuntimeError, match="metadata missing"):
        builder.update_history({"ticker": "TEST", "symbol": "TEST.DE"})


def test_scanner_metrics_calculates_trend_and_momentum():
    dates = pd.bdate_range("2025-01-01", periods=260)
    prices = pd.Series(range(100, 360), index=dates, name="TEST")
    result = builder.calculate_scanner_metrics({"TEST": prices})["TEST"]
    assert result["scanner_status"] == "READY"
    assert result["return_3m"] is not None
    assert result["sma200"] is not None
    assert result["trend_score"] == 3
    assert 0 <= result["score"] <= 100


def test_scanner_metrics_does_not_score_short_history():
    dates = pd.bdate_range("2025-01-01", periods=90)
    prices = pd.Series(range(100, 190), index=dates, name="SHORT")
    result = builder.calculate_scanner_metrics({"SHORT": prices})["SHORT"]
    assert result["scanner_status"] == "INSUFFICIENT_HISTORY"
    assert result["score"] is None
    assert result["return_3m"] is not None


def test_unverified_mapping_remains_in_descriptive_research_with_clear_warning():
    dates = pd.bdate_range(end=pd.Timestamp.now().normalize(), periods=260)
    prices = pd.Series(range(100, 360), index=dates, name="UNVERIFIED")
    status, note, eligible = builder.history_eligibility(
        {"ticker": "UNVERIFIED", "mapping_verified": False}, prices
    )
    assert status == "OK_MAPPING_UNVERIFIED"
    assert "not independently verified" in note
    assert eligible is True


def test_verified_mapping_with_fresh_sufficient_history_is_eligible():
    dates = pd.bdate_range(end=pd.Timestamp.now().normalize(), periods=260)
    prices = pd.Series(range(100, 360), index=dates, name="VERIFIED")
    status, note, eligible = builder.history_eligibility(
        {"ticker": "VERIFIED", "mapping_verified": True}, prices
    )
    assert status == "OK"
    assert note == ""
    assert eligible is True


def test_verified_mapping_with_short_history_is_not_eligible():
    dates = pd.bdate_range(end=pd.Timestamp.now().normalize(), periods=40)
    prices = pd.Series(range(100, 140), index=dates, name="SHORT")
    status, note, eligible = builder.history_eligibility(
        {"ticker": "SHORT", "mapping_verified": True}, prices
    )
    assert status == "SHORT_HISTORY"
    assert eligible is False
