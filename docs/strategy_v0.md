# ETF Scanner Universe & Research Strategy

## Principle
**All instruments are potentially tradable.** Core ETFs are a reference/monitoring tier, not passive-only holdings or excluded candidates. Scanner may select SPYI, EMIM, IUSN or any other validated ETF if it ranks well and passes risk, data and execution filters.

## Universe (30 candidates)
- Core reference (3): SPYI (ACWI IMI), EMIM (Emerging Markets IMI), IUSN (developed small caps).
- Broad benchmarks (4): SPYL (S&P 500), SXRV (Nasdaq-100), EXSA (STOXX Europe 600), SPPW (MSCI World).
- Country markets (14): Japan, China, Taiwan, South Korea, India, UK, Germany, France, Canada, Australia, Switzerland, Brazil, Mexico, South Africa.
- Factors (3): ZPRV US small-cap value, ZPRX Europe small-cap value, XDEM World momentum.
- Themes (6): SEC0 semiconductors, XAIX AI & Big Data, LOCK digital security, QDVE US IT, IROB robotics, U3O8 uranium miners.

All product identities, ISINs, exchange/venue, currency, IBKR contract, provider ticker, history and liquidity remain validation items. Unresolved mappings are blocked from data download; never silently substitute.

## Scanner scoring (initial research design)
1. Relative strength and multi-horizon momentum.
2. Trend: close vs SMA50/SMA200, slope and consistency.
3. Volatility: ATR, realized volatility and regime.
4. Setup: rule-defined breakout, pullback/continuation, etc.
5. Risk-adjusted opportunity: stop distance, reward/risk estimate, drawdown and gap risk.
6. Tradability: liquidity, bid-ask spread, commission, taxes and venue.
7. Data quality: missing/stale bars, corporate actions and history length.

Outputs: Strong candidate / Watchlist / Neutral / Avoid; include reasons, components, signal timestamp and entry/stop/exit plan. Zero signals is valid.

## Portfolio-aware controls
- Correlation and overlap; cluster exposures and avoid counting similar ETFs as independent.
- Core holdings are context, not a trading restriction.
- User-reported holdings: SPYI, EMIM, SEC0; weights unknown.

## Backtest protocol
Signals after daily close; execution no earlier than next session. Include spread, commission, slippage and relevant tax assumptions, with sensitivity tests. Chronological out-of-sample and walk-forward testing, benchmark comparison, robustness checks, and paper trading. Prevent look-ahead bias.
