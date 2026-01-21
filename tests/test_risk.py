import pandas as pd
import numpy as np

from finance.risk import (
    compute_volatility,
    compute_covariance_matrix,
    compute_correlation_matrix
)


def test_volatility_non_negative():
    returns = pd.DataFrame({
        "AAPL": [0.01, -0.02, 0.03],
        "MSFT": [0.02, 0.01, -0.01]
    })

    vol = compute_volatility(returns)

    assert (vol >= 0).all()


def test_covariance_matrix_symmetry():
    returns = pd.DataFrame({
        "AAPL": [0.01, -0.02, 0.03],
        "MSFT": [0.02, 0.01, -0.01]
    })

    cov = compute_covariance_matrix(returns)

    pd.testing.assert_frame_equal(cov, cov.T)


def test_correlation_bounds():
    returns = pd.DataFrame({
        "AAPL": [0.01, -0.02, 0.03],
        "MSFT": [0.02, 0.01, -0.01]
    })

    corr = compute_correlation_matrix(returns)

    assert ((corr >= -1) & (corr <= 1)).all().all()
