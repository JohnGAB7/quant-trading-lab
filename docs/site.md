# Quant Trading Lab Web

Static educational dashboard deployed with GitHub Pages.

## Workflow
- Manual run: Actions → Build and Deploy Quant Trading Lab → Run workflow.
- Scheduled run: every Monday at 06:17 UTC.
- The builder maintains a persistent daily price cache in `data/history/<ETF>_daily.csv` plus metadata recording the Yahoo symbol identity and last full refresh. Symbol changes are rejected to prevent mixing two instruments' histories; manual cache rebuild is required after confirming a mapping.
- Provider requests retry up to 3 times (2s, then 4s); repeated empty responses are treated as no data and do not erase an existing cache.
- Data quality gate: at least 15 of 30 ETF series must have at least 252 valid daily observations and be no more than 14 calendar days stale. Otherwise the workflow fails before publishing.
- Before output files are written, the dataset is validated for expected universe size, unique tickers, 12 monthly rows per ETF, and minimum valid-series count. Output files are replaced atomically to avoid partial artifacts.
- First run downloads the full available history; subsequent runs fetch from the last cached date with a 10-calendar-day overlap, merge, deduplicate and validate. A full history refresh is forced every 90 days.
- The pipeline commits cache changes back to the repository before deploying. If a provider request fails or returns empty data, the existing cache is retained.
- Dashboard JSON/CSV outputs are rebuilt from the stored histories under `site/data` and deployed.

## Enable GitHub Pages
Repository Settings → Pages → Build and deployment → Source: **GitHub Actions**. The first deployment requires this setting and repository Pages permissions.

## Market identity and data sources
The public site is independent of IBKR. It uses ETF names/tickers and Yahoo Finance candidate symbols solely to retrieve market history. ISINs and broker-specific contract mappings are not needed for its analysis or displayed dataset. The user can later use the ETF name/ticker to locate the instrument in IBKR and execute manually; that broker-side identification is outside this site's scope.

Yahoo availability is a provider check only (the audit now counts only positive Close values). Data source symbols may still be candidates, not a guarantee of correct instrument identity, liquidity, spreads or execution access. Failed/short history remains visible in the audit table and is not silently replaced.

## Persistence and limitations
The cache is versioned in Git and publicly visible because the repository is public. Daily history is compact for this 30-ETF universe; if size becomes material, migrate the cache to object storage or a database. The incremental fetch uses a small overlap to refresh recent rows but does not independently validate corporate-action adjustments or vendor methodology.

The dashboard is research-only; not a trading signal or financial advice.


## ETF Research Dashboard

The public dashboard now includes an ETF scanner, group filters, ranking by trailing returns or a transparent heuristic score, a deep-dive metrics panel, and trailing price charts. Scanner metrics are generated from available daily histories: 1/3/6/12-month returns, SMA20/50/200, trend alignment, 20/63-day annualized volatility, and drawdown from the trailing 252-session high. The composite score is an uncalibrated descriptive heuristic and is not a forecast or signal. Shorter histories are eligible for scanning once 60 observations and freshness requirements are met; trend scores require sufficient data for SMA200. Seasonality is calculated only for ETFs with at least eight years of daily history, and monthly cells require at least eight yearly observations. ETFs without enough history remain visible with missing values, not zeros. The payload also contains the trailing 252 daily closes for charting.


## Interactive Quantitative Theory library

The site contains a client-side searchable library (site/assets/theory.js) mounted in the Quant Library section. Topics are filterable by category and include intuition, formula/definition, application to the scanner, limitations and illustrative Python snippets where applicable. Coverage includes technical indicators, returns/statistics, econometrics, time series, machine learning, portfolio risk and backtesting. It is educational material, not calibrated strategy guidance.
