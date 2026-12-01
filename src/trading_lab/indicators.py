"""Technical indicators for Trading Lab research."""

import pandas as pd


def sma(series: pd.Series, window: int) -> pd.Series:
    """Simple moving average."""
    if window <= 0:
        raise ValueError("window must be positive")
    return series.rolling(window=window, min_periods=window).mean()


def atr(data: pd.DataFrame, window: int = 14) -> pd.Series:
    """Average True Range using OHLC columns: High, Low, Close."""
    if window <= 0:
        raise ValueError("window must be positive")
    previous_close = data["Close"].shift(1)
    true_range = pd.concat(
        [
            data["High"] - data["Low"],
            (data["High"] - previous_close).abs(),
            (data["Low"] - previous_close).abs(),
        ],
        axis=1,
    ).max(axis=1)
    return true_range.rolling(window=window, min_periods=window).mean()
