"""Command-line entry point for downloading research price data."""
import argparse
from .data import download_prices

DEFAULT_TICKERS = ["EUNL.DE","EMIM.AS","IUSN.DE","SXR8.DE","SXRV.DE","EXSA.DE","SPYI.DE","XMK9.DE","QDV5.DE","SEC0.DE","XAIX.DE","WTI2.DE","W1TB.DE","L0CK.DE","CBRS.DE","IROB.DE","2B76.DE","DFEN.DE","U3O8.DE","IQQH.DE"]

def build_parser():
    parser = argparse.ArgumentParser(description="Download daily ETF research data.")
    parser.add_argument("--tickers", nargs="+", default=DEFAULT_TICKERS)
    parser.add_argument("--start", default="2015-01-01")
    parser.add_argument("--end", default=None, help="Exclusive end date.")
    parser.add_argument("--output", default="data/raw")
    return parser

def main():
    args = build_parser().parse_args()
    datasets = download_prices(args.tickers, args.start, args.end, args.output)
    for ticker, data in datasets.items():
        print(f"{ticker}: {len(data):,} rows | {data.index.min().date()} → {data.index.max().date()}")

if __name__ == "__main__":
    main()
