# Quant Trading Lab

Quantitative research lab for systematic swing-trading, ETF scanning, backtesting, risk management and paper trading.

> Educational only; no financial advice or return guarantees. Initial phase is simulation-only.

## ETF universe — maximum 20

**Priority core**
- `EUNL.DE` — MSCI World developed markets
- `EMIM.AS` — MSCI Emerging Markets IMI
- `IUSN.DE` — MSCI World Small Cap (developed-market small caps)

**Regional benchmarks**
- `SXR8.DE` — S&P 500
- `SXRV.DE` — Nasdaq-100
- `EXSA.DE` — STOXX Europe 600
- `SPYI.DE` — MSCI ACWI IMI global benchmark
- `XMK9.DE` — Japan
- `QDV5.DE` — India

**Tactical themes**
- `SEC0.DE` — Semiconductors
- `XAIX.DE` — AI & Big Data
- `WTI2.DE` — AI, alternative index methodology
- `W1TB.DE` — Cybersecurity
- `L0CK.DE` — Digital Security
- `CBRS.DE` — Cybersecurity alternative
- `IROB.DE` — Robotics & automation
- `2B76.DE` — Automation & robotics alternative
- `DFEN.DE` — Defense
- `NUK.DE` — Uranium & nuclear technologies
- `IQQH.DE` — Clean energy

The core three are the structural priority. The others are a tactical opportunity universe, not a simultaneous buy-list. Thematic overlap and correlation must be monitored.

**Ticker symbols are provisional Yahoo Finance mappings** and must be individually verified for correct fund identity, exchange, currency, historical coverage and data quality. Never silently substitute if a symbol fails.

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
```powershell
$env:PYTHONPATH = "src"
python -m trading_lab.cli --start 2015-01-01
```
```bash
PYTHONPATH=src python -m trading_lab.cli --start 2015-01-01
```
Override tickers: `python -m trading_lab.cli --tickers EUNL.DE EMIM.AS IUSN.DE`. CSVs are saved in `data/raw/` (ignored by Git).

## Test
```powershell
$env:PYTHONPATH = "src"
pytest
```

## Workflow
Validate ticker mappings/data first; define rules; backtest with realistic costs, spread/slippage and no look-ahead; evaluate drawdown, expectancy, profit factor, turnover and robustness; compare benchmarks; paper trade before considering real money.

No leverage, averaging down or revenge trading. Risk rules and capital allocation remain provisional.
