"""Command-line entry point for downloading research price data."""

import argparse
from .data import download_prices

DEFAULT_TICKERS = ["SXR8.DE", "SXRV.DE"]

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Download daily ETF price data for research.")
    parser.add_argument("--tickers", nargs="+", default=DEFAULT_TICKERS)
    parser.add_argument("--start", default="2015-01-01")
    parser.add_argument("--end", default=None, help="Exclusive end date; defaults to latest available.")
    parser.add_argument("--output", default="data/raw")
    return parser

def main() -> None:
    args = build_parser().parse_args()
    datasets = download_prices(args.tickers, args.start, args.end, args.output)
    for ticker, data in datasets.items():
        print(f"{ticker}: {len(data):,} rows | {data.index.min().date()} → {data.index.max().date()}")

if __name__ == "__main__":
    main()
