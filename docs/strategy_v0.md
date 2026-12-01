# ETF Scanner Universe & Research Strategy

## Target universe: 30 instruments
This is an opportunity-scanning universe, not a simultaneous buy list.

### Core (3)
- SPPW — MSCI World developed markets
- EMIM — Emerging Markets IMI
- IUSN — developed-world small caps

### Global/regional benchmarks (4)
- SPYI — ACWI IMI global benchmark
- SPYL — S&P 500
- SXRV — Nasdaq-100
- EXSA — STOXX Europe 600

### Country markets (14)
Japan, China, Taiwan, South Korea, India, United Kingdom, Germany, France, Canada, Australia, Switzerland, Brazil, Mexico, South Africa. Candidate ISINs and ticker mappings are recorded in config/settings.yaml and the ETF audit. Listing, ISIN, venue, currency and data-provider symbol must be verified before use.

### Factors (3)
ZPRV — US Small Cap Value; ZPRX — Europe Small Cap Value; XDEM — World Momentum.

### Themes (6)
SEC0 — Semiconductors; XAIX — AI & Big Data; LOCK — Cybersecurity; QDVE — US Information Technology; IROB — Robotics; U3O8 — Uranium miners.

## Scanner design
Rank candidates using multi-horizon relative strength, momentum, trend (price vs SMA50/SMA200 and slope), volatility/ATR, drawdown, liquidity/spread proxy, data quality and setup. Separate core market context from tactical opportunities.

Calculate pairwise correlation, index/sector/constituent overlap and concentration to avoid treating highly correlated ETFs as independent signals. Signals only after daily bar close; simulated execution on next-session assumptions with spread, commissions, slippage and applicable taxes. Avoid look-ahead bias. Validate chronologically and with walk-forward/out-of-sample testing. Compare with suitable benchmarks. Paper trade before live trading.
