# Risk Policy — Research Phase

## Simulated account
- Starting balance: €1,000 (assumption for the experiment).
- Planned risk per trade: €5 (0.5%).
- No leverage, margin, options, CFDs, or short selling in the first version.
- Maximum simultaneous positions: provisional limit of 2; correlated exposure must be considered.

## Position sizing
Position size should be computed from the distance between entry and stop, subject to liquidity and account constraints.

`shares = floor(risk_budget / (entry_price - stop_price))` for a long position, when the denominator is positive.

The position must also respect available capital and any minimum lot rules. Risk is not guaranteed to be capped during gaps or abnormal market conditions.

## Stops and loss limits
Stops are research assumptions and may not execute at the intended price.
Daily/weekly loss limits and a pause protocol will be specified before paper trading.

## Behavioral rules
- No revenge trading.
- No moving a stop farther away to avoid taking a loss.
- No adding to a losing position.
- No trade without a recorded setup and predefined risk.
- Review performance on a fixed schedule, not after every emotional fluctuation.

## Before live trading
Live trading remains disabled until data quality, backtest methodology, out-of-sample robustness, paper-trading results, broker costs, and Belgian tax implications are reviewed.
