# Data Source Notes

## Initial provider: Yahoo Finance via yfinance
- Use: research and learning only.
- Instruments:
  - `SXR8.DE`: iShares Core S&P 500 UCITS ETF, Xetra, EUR listing.
  - `SXRV.DE`: iShares Nasdaq 100 UCITS ETF, Xetra, EUR listing.
- Frequency: daily.
- Download setting: `auto_adjust=True`; adjusted prices reflect provider adjustment methodology.
- CSV output: one file per ticker in `data/raw/`.
- Market-date index retained; download API end date is exclusive.
- Raw files are excluded from Git.

## Important distinction
These are European-listed UCITS ETFs tracking US indices. EUR listing/trading currency does not mean the underlying exposure is European or currency-hedged.

## Limitations
Yahoo data may contain errors, revisions, missing observations, and provider-specific adjustments. Verify before consequential decisions. Not a real-time feed and not for live execution.

Record retrieval date, provider, ticker, date range, adjustment setting, and cleaning decisions. Later compare against a second source.
