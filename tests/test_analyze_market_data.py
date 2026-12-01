from pathlib import Path

import pandas as pd

from scripts.analyze_market_data import analyze_file


def test_analyze_file_reports_basic_metrics(tmp_path: Path):
    path = tmp_path / "TEST_daily.csv"
    dates = pd.to_datetime(["2024-01-02", "2024-01-03", "2024-01-04"])
    pd.DataFrame(
        {
            "Open": [10, 11, 12],
            "High": [11, 12, 13],
            "Low": [9, 10, 11],
            "Close": [10, 11, 12],
            "Volume": [100, 200, 300],
        },
        index=dates,
    ).rename_axis("Date").to_csv(path)

    result = analyze_file(path)
    assert result["status"] == "OK"
    assert result["rows"] == 3
    assert result["duplicate_dates"] == 0
    assert result["invalid_ohlc"] == 0
    assert result["total_return_pct"] == 20.0


def test_analyze_file_detects_invalid_ohlc(tmp_path: Path):
    path = tmp_path / "BAD_daily.csv"
    dates = pd.to_datetime(["2024-01-02"])
    pd.DataFrame(
        {"Open": [10], "High": [9], "Low": [8], "Close": [10], "Volume": [5]},
        index=dates,
    ).rename_axis("Date").to_csv(path)

    result = analyze_file(path)
    assert result["status"] == "OK"
    assert result["invalid_ohlc"] == 1
