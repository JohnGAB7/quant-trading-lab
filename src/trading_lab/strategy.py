"""Strategy signal logic. Rules are placeholders pending specification."""

import pandas as pd
from .indicators import sma


def add_trend_features(data: pd.DataFrame) -> pd.DataFrame:
    """Return a copy with SMA50/SMA200 and a basic trend flag."""
    result = data.copy()
    result["SMA50"] = sma(result["Close"], 50)
    result["SMA200"] = sma(result["Close"], 200)
    result["trend_up"] = (result["Close"] > result["SMA200"]) & (
        result["SMA50"] > result["SMA200"]
    )
    return result


def generate_signals(data: pd.DataFrame) -> pd.Series:
    """Placeholder: returns False until entry/confirmation rules are finalized."""
    features = add_trend_features(data)
    return pd.Series(False, index=features.index, name="entry_signal")
