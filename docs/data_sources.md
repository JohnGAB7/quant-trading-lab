# Data Source Notes

## Initial provider: Yahoo Finance via yfinance

- Python package: `yfinance`
- Intended use in this repository: research and learning only.
- Instruments initially: SPY and QQQ.
- Frequency: daily.
- Download setting: `auto_adjust=True`; OHLC prices are adjusted according to yfinance's adjustment behavior (including corporate actions reflected by the provider).
- Saved format: CSV, one file per ticker, under `data/raw/`.
- Date convention: the provider's market-date index is retained; end date is exclusive according to the download API.
- Raw files are excluded from Git by `.gitignore`.

### Limitations and cautions

Yahoo Finance data may contain errors, revisions, missing observations, and provider-specific adjustments. Verify the data and terms before using it for any consequential decision. This data is not a real-time feed and must not be used for live execution.

For research, record the download date, provider, ticker, date range, adjustment setting, and any cleaning decisions. Later, compare with a second source before trusting conclusions.
