# Data Source Notes

Research data initially via Yahoo Finance/yfinance, daily bars, adjusted OHLC, CSVs in `data/raw/` (Git ignored).

ETF universe is European-listed UCITS products, EUR listings preferred. Configured ticker strings are candidate Yahoo Finance symbols and require a mapping audit (instrument identity, exchange, currency, dates, duplicates, missing data, adjustment conventions) before analysis. Failed symbols must be reported and resolved explicitly, not silently replaced.

Core priority: EUNL.DE (developed MSCI World), EMIM.AS (Emerging Markets IMI), IUSN.DE (developed-market small caps). Thematic ETFs may overlap heavily; track correlation and constituent concentration.

Data-quality checks: duplicate dates, missing sessions, null OHLC, positive prices, OHLC consistency, outlier gaps, volume availability, stale data and correct symbol mapping. Record provider/retrieval date, symbol, exchange, currency, range and cleaning decisions. Historical vendor data is not a real-time feed and may be revised.
