# Strategy Hypothesis v0 — Trend + Pullback

**Status:** Hypothesis only; not yet tested. Candidate rules for research, not a recommendation to trade.

## Universe
European-listed UCITS ETFs traded in EUR on Xetra:
- **SXR8.DE** — iShares Core S&P 500 UCITS ETF, accumulating.
- **SXRV.DE** — iShares Nasdaq 100 UCITS ETF, accumulating.

These are European-listed ETFs tracking US indices—not European-equity indices. EUR trading does not remove underlying USD exposure.

## Timeframe
Daily OHLCV bars. Signals evaluated only after a bar has closed. Execution assumptions must not use unavailable information.

## Candidate trend filter
- Close above SMA200.
- SMA50 above SMA200 (optional condition to compare, not assume).

## Candidate pullback condition
Pullback toward SMA50 or a volatility-adjusted zone, with confirmation rule to be specified and tested.

## Entry
Not finalized. Define a reproducible trigger and use next-session execution assumptions to avoid look-ahead bias.

## Exit
Research initial stop based on ATR or recent swing low, profit target/trailing exit, and time-based exit. Compare variants without selecting solely on in-sample performance.

## Validation
Chronological train/test split, walk-forward evaluation, benchmark against buy-and-hold of the same ETF, realistic costs, trade count, and uncertainty.
