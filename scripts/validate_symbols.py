"""Validate configured Yahoo Finance symbols using recent daily history.

Run from repository root:
    python scripts/validate_symbols.py
Optional:
    python scripts/validate_symbols.py --period 1y --output data/reports/yahoo_symbol_audit.csv

This is a provider-availability check, NOT validation of an IBKR contract or
an executable quote. It intentionally does not download the full history.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

import pandas as pd
import yaml


SYMBOL_KEYS = {"yahoo_symbol", "yahoo_symbol_candidate"}


def configured_symbols(config_path: Path) -> list[str]:
    """Collect and deduplicate provider symbols from nested YAML config."""
    with config_path.open("r", encoding="utf-8") as handle:
        config = yaml.safe_load(handle) or {}

    found: set[str] = set()

    def walk(value):
        if isinstance(value, dict):
            for key, child in value.items():
                if key in SYMBOL_KEYS and isinstance(child, str) and child.strip():
                    found.add(child.strip())
                else:
                    walk(child)
        elif isinstance(value, list):
            for child in value:
                walk(child)

    walk(config)
    return sorted(found)


def validate_symbol(symbol: str, period: str = "3mo") -> dict:
    """Check recent daily history and return a flat report row."""
    import yfinance as yf

    ticker = yf.Ticker(symbol)
    try:
        hist = ticker.history(
            period=period, interval="1d", auto_adjust=True, actions=False
        )
        if hist is None or hist.empty:
            return {
                "symbol": symbol, "status": "NO_DATA", "rows": 0, "valid_close_rows": 0,
                "first_date": "", "last_date": "", "median_volume": "",
                "currency": "", "error": "Empty history returned",
            }

        close = hist.get("Close")
        volume = hist.get("Volume")
        valid_close = pd.to_numeric(close, errors="coerce") if close is not None else pd.Series(dtype=float)
        valid_close = valid_close.dropna()
        valid_close = valid_close[valid_close > 0]
        median_volume = (
            float(volume.dropna().median())
            if volume is not None and not volume.dropna().empty else None
        )

        currency = ""
        try:
            fast_info = ticker.fast_info
            currency = fast_info.get("currency", "") if fast_info else ""
        except Exception:
            # Currency metadata is optional; price history may still be valid.
            currency = ""

        return {
            "symbol": symbol,
            "status": "OK" if len(valid_close) else "INVALID_CLOSE",
            "rows": int(len(hist)),
            "valid_close_rows": int(len(valid_close)),
            "first_date": str(hist.index.min().date()),
            "last_date": str(hist.index.max().date()),
            "median_volume": median_volume,
            "currency": currency,
            "error": "",
        }
    except Exception as exc:
        return {
            "symbol": symbol, "status": "ERROR", "rows": 0, "valid_close_rows": 0,
            "first_date": "", "last_date": "", "median_volume": "",
            "currency": "", "error": f"{type(exc).__name__}: {exc}",
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="config/settings.yaml")
    parser.add_argument("--period", default="3mo", help="yfinance period, e.g. 3mo or 1y")
    parser.add_argument("--output", default="data/reports/yahoo_symbol_audit.csv")
    args = parser.parse_args()

    symbols = configured_symbols(Path(args.config))
    if not symbols:
        parser.error(f"No Yahoo symbols found in config: {args.config}")

    print(f"Checking {len(symbols)} configured Yahoo symbols ({args.period})...")
    rows = [validate_symbol(symbol, args.period) for symbol in symbols]
    report = pd.DataFrame(rows).sort_values(["status", "symbol"])

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    report.to_csv(output, index=False)

    print(report[["symbol", "status", "rows", "first_date", "last_date", "currency"]].to_string(index=False))
    print(f"\nReport: {output}")
    ok = int((report["status"] == "OK").sum())
    print(f"\nPassed: {ok}/{len(report)}")
    return 0 if ok == len(report) else 1


if __name__ == "__main__":
    sys.exit(main())
