"""Position sizing helpers."""

import math


def shares_for_risk(
    risk_budget: float, entry_price: float, stop_price: float
) -> int:
    """Calculate integer shares for a long trade; returns 0 for invalid inputs."""
    if risk_budget <= 0 or entry_price <= stop_price or stop_price <= 0:
        return 0
    return max(0, math.floor(risk_budget / (entry_price - stop_price)))


def risk_amount(shares: int, entry_price: float, stop_price: float) -> float:
    """Nominal price risk for a long position, excluding gaps and costs."""
    if shares <= 0 or entry_price <= stop_price:
        return 0.0
    return shares * (entry_price - stop_price)
