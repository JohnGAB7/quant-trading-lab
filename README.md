# Quant Trading Lab

Personal quantitative trading research: systematic swing trading, backtesting, risk management, and paper trading.

> **Disclaimer:** Educational and experimental only. No promised returns or financial advice. Initial work is simulation-only.

## Initial scope
- Instruments: European-listed UCITS ETFs traded in EUR on Xetra
- Tickers: **SXR8.DE** (S&P 500) and **SXRV.DE** (Nasdaq-100)
- Style: swing trading; daily bars
- Hypothesis: trend filter + pullback + risk-based sizing
- Simulated account: €1,000; proposed risk €5 per trade (0.5%)
- No leverage; live trading out of scope

## Structure
```text
quant-trading-lab/
├── config/
├── data/                 # Local market data (ignored by Git)
├── docs/
├── notebooks/
├── src/trading_lab/
│   ├── data.py
│   ├── cli.py
│   ├── indicators.py
│   ├── strategy.py
│   ├── risk.py
│   └── backtest.py
└── tests/
```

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

## Download daily history
```powershell
# Windows PowerShell, from repo root
$env:PYTHONPATH = "src"
python -m trading_lab.cli --tickers SXR8.DE SXRV.DE --start 2015-01-01
```
```bash
# macOS/Linux
PYTHONPATH=src python -m trading_lab.cli --tickers SXR8.DE SXRV.DE --start 2015-01-01
```
Optional end date (exclusive): `--end 2025-01-01`.

Files are saved in `data/raw/`, excluded from Git. See [data source notes](docs/data_sources.md).

## Run tests
```powershell
$env:PYTHONPATH = "src"
pytest
```

## Workflow
1. Specify strategy rules before coding.
2. Document source and terms.
3. Validate data quality.
4. Backtest with costs, spreads, slippage, and no look-ahead bias.
5. Review expectancy, drawdown, profit factor, turnover, sensitivity.
6. Compare buy-and-hold and out-of-sample results.
7. Paper trade before any real capital.

## Principles
No leverage; never trade to recover losses; no default averaging down; log every trade; include costs and applicable taxes; avoid overfitting.
