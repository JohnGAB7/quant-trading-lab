# Quant Trading Lab

A personal quantitative trading research project focused on systematic swing-trading research, backtesting, risk management, and paper trading.

> **Disclaimer:** This repository is educational and experimental. It is not financial advice, does not promise returns, and must not be used to execute live trades without extensive validation. Initial work is simulation-only.

## Initial research scope

- Market: liquid US index ETFs (initial candidates: SPY, QQQ; instruments to be finalized)
- Style: swing trading
- Timeframe: daily bars
- Strategy hypothesis: trend filter + pullback + risk-based position sizing
- Initial simulated account: €1,000
- Planned risk per trade: €5 (0.5% of simulated capital)
- Leverage: none
- Live trading: explicitly out of scope for the initial project

## Structure

```text
quant-trading-lab/
├── config/
├── data/                 # Local market data (ignored by Git)
├── docs/
├── notebooks/
├── src/trading_lab/
│   ├── data.py           # Download + OHLCV validation
│   ├── cli.py            # Data download command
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

## Download historical data

Download daily adjusted OHLCV data for SPY and QQQ beginning in 2015:

```bash
# Windows PowerShell, from the repository root
$env:PYTHONPATH = "src"
python -m trading_lab.cli --tickers SPY QQQ --start 2015-01-01

# macOS/Linux
PYTHONPATH=src python -m trading_lab.cli --tickers SPY QQQ --start 2015-01-01
```

Optional end date (exclusive):

```bash
python -m trading_lab.cli --tickers SPY QQQ --start 2015-01-01 --end 2025-01-01
```

CSV files are saved in `data/raw/` and are intentionally excluded from Git. See [data source notes](docs/data_sources.md) for limitations.

## Run tests

```bash
# Windows PowerShell
$env:PYTHONPATH = "src"
pytest

# macOS/Linux
PYTHONPATH=src pytest
```

## Research workflow

1. Specify strategy rules before coding.
2. Document data sources and terms.
3. Validate data quality and missing observations.
4. Backtest with realistic transaction costs, spreads, slippage, and no look-ahead bias.
5. Review expectancy, drawdown, profit factor, turnover, and sensitivity.
6. Compare against buy-and-hold and out-of-sample periods.
7. Paper trade before any decision to use real capital.

## Research principles

- No leverage or margin.
- Never increase risk to recover losses.
- Never average down as a default rule.
- Every trade must have a recorded entry, exit, stop, rationale, and risk.
- Evaluate results after costs and relevant taxes.
- Avoid overfitting; preserve out-of-sample and walk-forward tests.
