"""Summarize quality and basic risk/return diagnostics for downloaded OHLCV CSVs.

Run:
    python scripts/analyze_market_data.py --input data/raw
    python scripts/analyze_market_data.py --input data/raw --output data/reports/market_data_quality.csv

Research diagnostics only; not a strategy backtest or trading recommendation.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


def analyze_file(path: Path) -> dict:
    try:
        df = pd.read_csv(path, parse_dates=["Date"], index_col="Date")
        required = {"Open", "High", "Low", "Close", "Volume"}
        missing_columns = sorted(required - set(df.columns))
        if missing_columns:
            return {
                "symbol": path.stem.replace("_daily", ""),
                "status": "MISSING_COLUMNS",
                "rows": len(df),
                "missing_columns": ",".join(missing_columns),
                "first_date": "",
                "last_date": "",
                "duplicate_dates": "",
                "missing_sessions_est": "",
                "max_gap_days": "",
                "close_missing": "",
                "invalid_ohlc": "",
                "total_return_pct": "",
                "annualized_vol_pct": "",
                "max_drawdown_pct": "",
                "median_volume": "",
                "median_turnover_proxy": "",
                "error": "",
            }

        df = df.sort_index()
        close = pd.to_numeric(df["Close"], errors="coerce")
        close_valid = close.dropna()
        volume = pd.to_numeric(df["Volume"], errors="coerce").fillna(0)
        returns = close.pct_change().dropna()
        drawdown = close / close.cummax() - 1
        gaps = df.index.to_series().diff().dt.days.dropna()

        invalid_ohlc = (
            (df["High"] < df[["Open", "Close", "Low"]].max(axis=1))
            | (df["Low"] > df[["Open", "Close", "High"]].min(axis=1))
            | (df[["Open", "High", "Low", "Close"]] <= 0).any(axis=1)
        )
        expected_bdays = len(pd.bdate_range(df.index.min(), df.index.max()))
        missing_est = max(expected_bdays - len(df), 0)

        median_turnover = (close * volume).median()
        annual_vol = returns.std(ddof=1) * (252**0.5) * 100 if len(returns) > 1 else float("nan")
        total_return = (close_valid.iloc[-1] / close_valid.iloc[0] - 1) * 100 if len(close_valid) >= 2 else float("nan")

        return {
            "symbol": path.stem.replace("_daily", ""),
            "status": "OK",
            "rows": int(len(df)),
            "missing_columns": "",
            "first_date": str(df.index.min().date()) if len(df) else "",
            "last_date": str(df.index.max().date()) if len(df) else "",
            "duplicate_dates": int(df.index.duplicated().sum()),
            "missing_sessions_est": missing_est,
            "max_gap_days": int(gaps.max()) if len(gaps) else 0,
            "close_missing": int(close.isna().sum()),
            "invalid_ohlc": int(invalid_ohlc.sum()),
            "total_return_pct": round(float(total_return), 3) if pd.notna(total_return) else "",
            "annualized_vol_pct": round(float(annual_vol), 3) if pd.notna(annual_vol) else "",
            "max_drawdown_pct": round(float(drawdown.min() * 100), 3) if len(drawdown) else "",
            "median_volume": round(float(volume.median()), 2) if len(volume) else "",
            "median_turnover_proxy": round(float(median_turnover), 2) if pd.notna(median_turnover) else "",
            "error": "",
        }
    except Exception as exc:
        return {
            "symbol": path.stem.replace("_daily", ""),
            "status": "ERROR",
            "rows": 0,
            "missing_columns": "",
            "first_date": "",
            "last_date": "",
            "duplicate_dates": "",
            "missing_sessions_est": "",
            "max_gap_days": "",
            "close_missing": "",
            "invalid_ohlc": "",
            "total_return_pct": "",
            "annualized_vol_pct": "",
            "max_drawdown_pct": "",
            "median_volume": "",
            "median_turnover_proxy": "",
            "error": f"{type(exc).__name__}: {exc}",
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="data/raw", help="Directory containing *_daily.csv")
    parser.add_argument("--output", default="data/reports/market_data_quality.csv")
    args = parser.parse_args()

    files = sorted(Path(args.input).glob("*_daily.csv"))
    if not files:
        parser.error(f"No *_daily.csv files found in {args.input}")

    report = pd.DataFrame([analyze_file(path) for path in files])
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    report.to_csv(output, index=False)

    cols = ["symbol", "status", "rows", "first_date", "last_date", "missing_sessions_est",
            "annualized_vol_pct", "max_drawdown_pct"]
    print(report[cols].to_string(index=False))
    print(f"\nReport: {output}")
    return 0 if (report["status"] == "OK").all() else 1


if __name__ == "__main__":
    raise SystemExit(main())
