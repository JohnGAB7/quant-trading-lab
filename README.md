# Quant Trading Lab

Quantitative research lab for systematic swing trading, ETF scanning, backtesting, risk management and paper trading.

> Educational only; no financial advice or return guarantees. Initial phase is simulation-only.

## Universe: 30 ETF candidates — all potentially tradable
No benchmark or Core instrument is permanently excluded from trading. Core is a reference tier.

- Core reference (3): SPYI, EMIM, IUSN.
- Broad benchmarks (4): SPYL, SXRV, EXSA, SPPW.
- Country markets (14): Japan, China, Taiwan, South Korea, India, UK, Germany, France, Canada, Australia, Switzerland, Brazil, Mexico, South Africa.
- Factors (3): ZPRV, ZPRX, XDEM.
- Themes (6): SEC0, XAIX, LOCK, QDVE, IROB, U3O8.

Current holdings reported by user: SPYI, EMIM, SEC0 (weights not provided). Country mappings and exact contracts are provisional until validated. See `config/settings.yaml` and `docs/etf_universe_audit_2026-12-01.md`.

## Setup
Python 3.11+ recommended.
```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

## Download
Only download validated symbols.
```powershell
$env:PYTHONPATH = "src"
python -m trading_lab.cli --tickers <validated-symbols> --start 2015-01-01
```
Data goes to `data/raw/` (ignored by Git).

## Test
```powershell
$env:PYTHONPATH = "src"
pytest
```

## Workflow
1. Validate identity, ISIN, IBKR contract, venue, currency, provider symbol, history, liquidity and spread.
2. Download/validate daily OHLCV.
3. Analyze returns, volatility, drawdown, correlation, missing observations and overlap.
4. Rank every validated candidate on momentum, trend, setup, volatility, risk and tradability.
5. Backtest with costs, next-session execution, no look-ahead, out-of-sample and walk-forward.
6. Paper trade before any live trading.

No leverage, averaging down or revenge trading. Risk rules and capital allocation remain provisional.


## Provider-symbol audit (Yahoo Finance)

Before downloading full histories, run a lightweight availability check on all configured provider symbols:

```powershell
python scripts/validate_symbols.py --period 3mo
```

The report is written to `data/reports/yahoo_symbol_audit.csv` (local data is git-ignored). It checks whether Yahoo returns recent daily data and records row count, date range, currency when available, and median volume. A successful Yahoo check does **not** validate the ISIN, IBKR contract, venue, or execution liquidity; those remain separate checks. The same check can also be run manually from GitHub Actions (`ETF Yahoo Symbol Audit`), with the CSV retained as an artifact.


## Market-data diagnostics

After downloading one or more validated symbols, run:

```powershell
python scripts/analyze_market_data.py --input data/raw
```

This creates `data/reports/market_data_quality.csv` with date coverage, row count, duplicate dates, approximate missing weekday observations, OHLC anomalies, return/volatility/drawdown diagnostics, median volume and a turnover proxy. The missing-session estimate is only a weekday approximation; it does not account for each exchange's holiday calendar. These diagnostics are descriptive, not a trading signal or backtest.


## ETF seasonality module

Once daily history is available in `data/raw/*_daily.csv`, run:

```powershell
$env:PYTHONPATH = "src"
python -m trading_lab.seasonality --input data/raw --output data/reports/seasonality --min-observations 8
```

Generated files include a file-level data audit, monthly metrics (mean, median, positive-month rate, standard deviation, t-test, confidence interval), raw and Benjamini-Hochberg adjusted p-values, first-half/second-half direction stability, underlying year-month observations, and three heatmaps. This is exploratory descriptive research, not a trading signal. See `docs/seasonality.md`.


## Public research website (GitHub Pages)

The repository includes a static seasonality dashboard in `site/` and an automated data pipeline:

- `scripts/build_seasonality_site.py` audits/downloads configured Yahoo Finance candidates, computes seasonality, and writes JSON/CSV data to `site/data/`.
- `.github/workflows/pages-seasonality.yml` deploys the site manually or weekly (Monday 06:17 UTC).
- To activate: Repository **Settings → Pages → Build and deployment → Source: GitHub Actions**. The first deployment is then run from **Actions → Build and Deploy Quant Trading Lab → Run workflow**.
- The site presents a heatmap, ETF explorer, statistics, theory and data-quality audit. It is educational, not a trading signal.

The data builder is a provider availability/history check; instrument identity, IBKR contract, trading venue, liquidity and spreads still require separate validation. See `docs/site.md`.


## Persistent historical data for the public website

The seasonality site is broker-independent: it analyzes ETF name/ticker plus Yahoo Finance candidate data symbols. ISIN and IBKR contract mappings are not required for the website. Execution, if any, is a separate manual step by identifying the ETF on IBKR.

The Pages pipeline keeps daily OHLCV history in `data/history/<ETF>_daily.csv`. The first run downloads available history; later runs fetch only since the last cached date with a 10-day overlap, merge/deduplicate/validate, and retain the cache if a download fails. GitHub Actions commits updated cache files before deployment. See `docs/site.md`.


## ETF Research Dashboard

The public dashboard now includes an ETF scanner, group filters, ranking by trailing returns or a transparent heuristic score, a deep-dive metrics panel, and trailing price charts. Scanner metrics are generated from available daily histories: 1/3/6/12-month returns, SMA20/50/200, trend alignment, 20/63-day annualized volatility, and drawdown from the trailing 252-session high. The composite score is an uncalibrated descriptive heuristic and is not a forecast or signal. Shorter histories are eligible for scanning once 60 observations and freshness requirements are met; trend scores require sufficient data for SMA200. Seasonality is calculated only for ETFs with at least eight years of daily history, and monthly cells require at least eight yearly observations. ETFs without enough history remain visible with missing values, not zeros. The payload also contains the trailing 252 daily closes for charting.


## Quantitative theory library

The public website includes an interactive French reference library searchable by topic and category. It covers technical indicators and rolling statistics, returns and descriptive statistics, econometrics/OLS diagnostics, time-series methods (stationarity, ACF/PACF, ADF/KPSS, ARIMA, cointegration, GARCH), machine learning and leakage prevention, portfolio risk, and backtesting/robustness. Each card provides intuition, a formula/definition, application to the lab, limitations and illustrative Python where relevant. These are educational summaries; methodology and formulas should be checked before research use.


## Trading Workbench prototype

Open `site/workbench.html` on the deployed site to structure a personal market hypothesis, save it locally in the browser, export the hypothesis journal as JSON, and calculate an illustrative swing-trade scenario. The calculator supports user-entered commissions, spread/slippage assumptions and Belgian TOB rate/cap. TOB is excluded from the result unless the user confirms the instrument-specific rate and cap; this is deliberately not a universal tax table. Browser storage is local to the device and is not synced. No market news feed, broker connection, live signal, or order execution is included. See `docs/TRADING_WORKBENCH_DESIGN.md`.


## Market Intelligence prototype

Open `site/intelligence.html` to explore macroeconomic transmission mechanisms and maintain a sourced event ledger. The mechanism lens is educational and conditional; it does not infer a live market regime. Events are manually entered with publication time, source URL, observed fact, interpretation, affected assets, horizon, confidence and counterargument. Entries remain in local browser storage and can be exported as JSON. No news API, live feed or automated sentiment scoring is connected.


## Official macro data observatory

The Market Intelligence page now queries three public official time series directly from the browser:
- ECB deposit facility rate (ECB Data Portal SDMX CSV; series `FM.D.U2.EUR.4F.KR.DFR.LEV`).
- Euro area real GDP growth (Eurostat `namq_10_gdp`, year-on-year chain-linked volume growth).
- Euro area seasonally adjusted unemployment rate (Eurostat `une_rt_m`).
- Euro area HICP annual inflation (Eurostat `prc_hicp_minr`, ECOICOP v2, all-items `CP00`, annual rate `RCH_A`, Euro area aggregate `EA21`).

The UI displays the observation period separately from browser collection time, links to each source, caches results locally for resilience, and exposes a manual refresh. It does not invent a market consensus, release calendar, or surprise score. Eurostat's API returns the latest dataset values and does not provide a complete vintage history; revisions and release-time backtesting therefore require a separate archival process. The macro module is browser-only and requires network access to the official endpoints.
