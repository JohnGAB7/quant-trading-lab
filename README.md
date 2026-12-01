# Trading Lab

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

## Project structure

```text
trading-lab/
├── config/
│   └── settings.yaml
├── data/
│   └── README.md
├── docs/
│   ├── strategy_v0.md
│   └── risk_policy.md
├── notebooks/
├── src/
│   └── trading_lab/
│       ├── __init__.py
│       ├── indicators.py
│       ├── strategy.py
│       ├── risk.py
│       └── backtest.py
├── tests/
├── .gitignore
└── requirements.txt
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

## Workflow

1. Write strategy rules before coding.
2. Obtain and document data sources and licensing/usage restrictions.
3. Build indicators and signal logic.
4. Backtest with realistic transaction costs, spreads, slippage, and no look-ahead bias.
5. Review expectancy, drawdown, profit factor, turnover, and sensitivity.
6. Paper trade before any decision to use real capital.

## Research principles

- No leverage or margin.
- Never increase risk to recover losses.
- Never average down as a default rule.
- Every trade must have a recorded entry, exit, stop, rationale, and risk.
- Evaluate results after costs and relevant taxes.
- Avoid overfitting; preserve out-of-sample and walk-forward tests.
