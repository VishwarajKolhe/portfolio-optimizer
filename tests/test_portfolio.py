import numpy as np

from finance.portfolio import (
    portfolio_return,
    portfolio_volatility,
    risk_contribution
)


def test_single_asset_portfolio():
    weights = np.array([1.0])
    returns = np.array([0.1])
    cov = np.array([[0.04]])

    assert portfolio_return(weights, returns) == 0.1
    assert portfolio_volatility(weights, cov) == 0.2


def test_two_asset_weights_sum():
    weights = np.array([0.5, 0.5])
    returns = np.array([0.1, 0.1])

    assert portfolio_return(weights, returns) == 0.1


def test_risk_contribution_sum_equals_volatility():
    weights = np.array([0.5, 0.5])
    cov = np.array([
        [0.04, 0.01],
        [0.01, 0.09]
    ])

    rc = risk_contribution(weights, cov)
    vol = portfolio_volatility(weights, cov)

    assert np.isclose(rc.sum(), vol)
