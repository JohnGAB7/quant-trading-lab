# Quant Trading Lab

Quantitative research lab for systematic swing trading, ETF scanning, backtesting, risk management and paper trading.

> Educational only; no financial advice or return guarantees. Initial phase is simulation-only.

## Watchlist universe (20 max)

### Core priority (3)
- **SPPW** — SPDR MSCI World (developed markets; TER 0.12%)
- **EMIM** — iShares Core MSCI Emerging Markets IMI
- **IUSN** — iShares MSCI World Small Cap

### Benchmarks / regional rotation (7)
- **SPYI** — SPDR MSCI ACWI IMI
- **SPYL** — SPDR S&P 500
- **SXRV** — iShares Nasdaq-100
- **EUN2** — EURO STOXX 50
- **EXSA** — STOXX Europe 600
- **XNKY** — Japan (exact mapping to validate)
- **IIND** — India (exact mapping to validate)

### Factor exposures (3)
- **ZPRV** — US Small Cap Value
- **ZPRX** — Europe Small Cap Value
- **XDEM** — World Momentum (exact mapping to validate)

### Tactical themes (7)
- **SEC0** — Semiconductors
- **XAIX** — AI & Big Data
- **LOCK** — Digital Security / cybersecurity
- **QDVE** — US Information Technology
- **IROB** — Robotics (exact mapping to validate)
- **U3O8** — Uranium miners
- **ZPRR** — Russell 2000 US Small Cap

Core trio is always highlighted. Other ETFs are candidates for tactical ranking, not a simultaneous buy list. ETFs overlap substantially; the scanner should account for correlations, common holdings and concentration.

## Ticker/data validation is a required first step
The list uses tickers seen in the user's IBKR watchlist. Before download, confirm instrument identity, ISIN, listing venue, trading currency, vendor symbol, history availability, spread/liquidity and data quality. Never silently substitute a symbol. IBKR ticker and Yahoo Finance symbols may differ.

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
After the symbol mapping audit, download via CLI using confirmed vendor symbols.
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

## Research workflow
1. Validate instrument mappings and market-data availability.
2. Keep core ETF dashboard separate from tactical ranking.
3. Rank by relative strength/momentum, trend, volatility, drawdown, liquidity/spread proxies and setup.
4. De-duplicate correlated instruments and common underlying exposure.
5. Backtest with costs, spreads, slippage, no look-ahead; evaluate drawdown, expectancy, profit factor, turnover and robustness.
6. Compare against benchmarks; walk-forward/out-of-sample; paper trade before real capital.

No leverage, averaging down or revenge trading. Risk rules and capital allocation remain provisional.
