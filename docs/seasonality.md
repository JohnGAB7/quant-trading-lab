# Seasonality module

## Run
```powershell
$env:PYTHONPATH = "src"
python -m trading_lab.seasonality --input data/raw --output data/reports/seasonality --min-observations 8
```

## Outputs
- `data_audit.csv`: file coverage, usable rows, date range, duplicate dates and close-quality checks.
- `monthly_metrics.csv`: per ETF/calendar month mean, median, positive-month rate, sample standard deviation, t-test, confidence interval, BH-adjusted p-value and chronological stability.
- `year_month_returns.csv`: underlying observations for reproducibility.
- `heatmap_mean_return.png`, `heatmap_median_return.png`, `heatmap_win_rate.png`.
- `interpretation.md`: generated cautious interpretation.

## Definitions
Calendar-month returns use the last valid adjusted close in each calendar month, then percentage change. This means the first return in a file is the first month after the first available month-end price. The test is a one-sample t-test against zero. BH correction controls false discovery rate across the 360 ETF-month tests present in a full universe (or the number of tests actually available).

Stability is a simple chronological split at the midpoint of the observed calendar years; it checks whether early and late mean returns have the same sign. It is not a formal structural-break test.

## Caveats
- Price-return seasonality, not a causal explanation.
- Short ETF histories create low sample sizes.
- Monthly observations may not be independent; p-values are exploratory.
- Missing sessions and month-end price gaps are not exchange-calendar corrected.
- Multiple comparisons, survivorship, data-provider adjustments, listing history and regime changes matter.
- No signal should be used for trading without costs, out-of-sample validation and paper trading.
