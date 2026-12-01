from trading_lab.risk import shares_for_risk, risk_amount


def test_position_sizing():
    shares = shares_for_risk(5, 100, 98)
    assert shares == 2
    assert risk_amount(shares, 100, 98) == 4


def test_invalid_stop():
    assert shares_for_risk(5, 100, 100) == 0
    assert shares_for_risk(5, 100, 102) == 0
