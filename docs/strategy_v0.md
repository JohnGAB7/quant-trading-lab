# Strategy Hypothesis v0 — Trend + Pullback

**Status:** Hypothesis only; not yet tested. These are candidate rules for research, not a recommendation to trade.

## Universe
Initially study liquid US index ETFs. Candidates: SPY and QQQ. Final universe selection should consider the user's access, product structure, currency, fees, and tax treatment.

## Timeframe
Daily OHLCV bars. Signals are evaluated only after a bar has closed. Execution assumptions must not use information unavailable at the decision time.

## Candidate trend filter
- Close above the 200-day simple moving average (SMA200).
- SMA50 above SMA200 (optional condition to compare, not assume).

## Candidate pullback condition
A pullback toward the SMA50 or a volatility-adjusted zone, with a confirmation rule to be specified and tested.

## Entry
No entry rule is finalized yet. We will define a reproducible trigger and use next-session execution assumptions to avoid look-ahead bias.

## Exit
To research:
- Initial stop based on ATR or recent swing low.
- Profit target or trailing exit.
- Time-based exit.
We will compare variants without selecting solely on in-sample performance.

## Validation
- Chronological train/test split.
- Walk-forward or rolling evaluation.
- Benchmark against buy-and-hold.
- Include fees, spread, slippage and realistic order execution.
- Report trade count and confidence/uncertainty; avoid conclusions from small samples.
