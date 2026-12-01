"""Market-data download and validation utilities.

Research only: data retrieved through yfinance is not guaranteed to be complete,
licensed for every use, or suitable for live execution.
"""

from pathlib import Path
from typing import Iterable

import pandas as pd

REQUIRED_COLUMNS = ["Open", "High", "Low", "Close", "Volume"]


def normalize_download(data: pd.DataFrame, ticker: str) -> pd.DataFrame:
    """Normalize yfinance output to a clean OHLCV frame with a DatetimeIndex."""
    if data is None or data.empty:
        raise ValueError(f"No data returned for {ticker}")

    frame = data.copy()

    # yfinance may return MultiIndex columns even for a single symbol.
    if isinstance(frame.columns, pd.MultiIndex):
        frame.columns = [
            col[0] if col[0] in REQUIRED_COLUMNS else col[-1]
            for col in frame.columns
        ]

    missing = [col for col in REQUIRED_COLUMNS if col not in frame.columns]
    if missing:
        raise ValueError(f"Missing OHLCV columns for {ticker}: {missing}")

    frame = frame[REQUIRED_COLUMNS].copy()
    frame.index = pd.to_datetime(frame.index)
    frame.index.name = "Date"
    frame = frame.sort_index()
    frame = frame[~frame.index.duplicated(keep="last")]
    frame = frame.dropna(subset=["Open", "High", "Low", "Close"])

    if (frame[["Open", "High", "Low", "Close"]] <= 0).any().any():
        raise ValueError(f"Non-positive price values found for {ticker}")
    if (frame["High"] < frame[["Open", "Close", "Low"]].max(axis=1)).any():
        raise ValueError(f"Invalid High values found for {ticker}")
    if (frame["Low"] > frame[["Open", "Close", "High"]].min(axis=1)).any():
        raise ValueError(f"Invalid Low values found for {ticker}")

    frame["Volume"] = frame["Volume"].fillna(0).astype("int64")
    return frame


def download_prices(
    tickers: Iterable[str],
    start: str,
    end: str | None = None,
    output_dir: str | Path = "data/raw",
) -> dict[str, pd.DataFrame]:
    """Download daily adjusted OHLCV prices and save one CSV per ticker."""
    import yfinance as yf

    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    results: dict[str, pd.DataFrame] = {}

    for raw_ticker in tickers:
        ticker = raw_ticker.strip().upper()
        if not ticker:
            continue

        downloaded = yf.download(
            ticker,
            start=start,
            end=end,
            interval="1d",
            auto_adjust=True,
            progress=False,
            actions=False,
            group_by="column",
            threads=False,
        )
        clean = normalize_download(downloaded, ticker)
        clean.to_csv(out_dir / f"{ticker}_daily.csv")
        results[ticker] = clean

    return results
