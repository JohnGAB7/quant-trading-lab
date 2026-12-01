import numpy as np
import pandas as pd

from trading_lab.seasonality import monthly_returns, analyze_seasonality, _bh_adjust


def test_monthly_returns_uses_month_end_close():
    idx = pd.date_range("2020-01-01", "2020-04-30", freq="B")
    close = pd.Series(np.arange(100, 100+len(idx), dtype=float), index=idx)
    result = monthly_returns(close)
    assert len(result) == 3
    assert result.index[0] == pd.Period("2020-02", freq="M")


def test_analysis_has_12_month_rows_and_metrics():
    dates = pd.date_range("2010-01-01", "2024-12-31", freq="B")
    close = pd.Series(100*np.exp(np.cumsum(np.random.default_rng(42).normal(0.0004, 0.01, len(dates)))), index=dates)
    metrics, matrix = analyze_seasonality({"TEST": close}, min_obs=8)
    assert len(metrics) == 12
    assert metrics["n"].min() >= 14
    assert {"mean_return", "median_return", "win_rate", "p_value", "p_adj_bh", "direction_stable"}.issubset(metrics.columns)
    assert len(matrix) == 180


def test_bh_adjustment_monotone_in_sorted_pvalues():
    adjusted = _bh_adjust([0.01, 0.04, 0.03, np.nan])
    assert np.isnan(adjusted[-1])
    assert adjusted[0] <= adjusted[1]
    assert adjusted[2] <= adjusted[1]
