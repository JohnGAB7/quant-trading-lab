import pandas as pd
import pytest

from trading_lab.data import normalize_download


def sample_frame():
    idx = pd.to_datetime(["2024-01-02", "2024-01-03", "2024-01-04"])
    return pd.DataFrame(
        {
            "Open": [100, 101, 102],
            "High": [102, 103, 104],
            "Low": [99, 100, 101],
            "Close": [101, 102, 103],
            "Volume": [1000, 1100, 1200],
        },
        index=idx,
    )


def test_normalize_data_sorts_and_selects_columns():
    frame = sample_frame().iloc[::-1]
    result = normalize_download(frame, "SPY")
    assert list(result.columns) == ["Open", "High", "Low", "Close", "Volume"]
    assert result.index.is_monotonic_increasing
    assert result.index.name == "Date"


def test_empty_data_raises():
    with pytest.raises(ValueError, match="No data"):
        normalize_download(pd.DataFrame(), "SPY")


def test_invalid_high_raises():
    frame = sample_frame()
    frame.loc[frame.index[0], "High"] = 98
    with pytest.raises(ValueError, match="Invalid High"):
        normalize_download(frame, "SPY")
