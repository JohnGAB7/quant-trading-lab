# Quant Trading Lab

Quantitative research lab for systematic swing trading, ETF scanning, backtesting, risk management and paper trading.

> Educational only; no financial advice or return guarantees. Initial phase is simulation-only.

## Target universe: 30 ETFs

- **Core (3):** SPPW MSCI World; EMIM Emerging Markets IMI; IUSN World Small Cap.
- **Benchmarks (4):** SPYI ACWI IMI; SPYL S&P 500; SXRV Nasdaq-100; EXSA STOXX Europe 600.
- **Country markets (14):** Japan, China, Taiwan, South Korea, India, UK, Germany, France, Canada, Australia, Switzerland, Brazil, Mexico, South Africa.
- **Factors (3):** ZPRV US Small Cap Value; ZPRX Europe Small Cap Value; XDEM World Momentum.
- **Themes (6):** SEC0 semiconductors; XAIX AI & Big Data; LOCK cybersecurity; QDVE US IT; IROB robotics; U3O8 uranium.

Country ETFs are selected by exposure and candidate ISINs; the IBKR ticker, exchange, trading currency, Yahoo/provider symbol and available history remain subject to validation. See `docs/etf_universe_audit_2026-12-01.md` and `config/settings.yaml`.

The universe is an opportunity scanner, not a buy-list. ETF overlap and correlation must be accounted for before signals are treated as independent.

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
Only download symbols after mapping/venue validation.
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
1. Validate product identity, ISIN, listing, currency, vendor symbol, history and spread/liquidity.
2. Download and validate daily OHLCV.
3. Exploratory analysis: returns, volatility, drawdown, correlation, missing observations.
4. Scanner: relative strength, trend, setup, volatility and liquidity.
5. Backtest with costs, no look-ahead, out-of-sample and walk-forward checks.
6. Paper trade before live trading.

No leverage, averaging down or revenge trading. Risk rules and capital allocation remain provisional.
