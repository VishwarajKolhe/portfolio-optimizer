import pandas as pd
import numpy as np

from finance.returns import compute_simple_returns, annualize_returns


def test_simple_returns_calculation():
    prices = pd.DataFrame({
        "AAPL": [100, 110, 121],
        "MSFT": [200, 220, 242]
    })

    returns = compute_simple_returns(prices)

    expected = pd.DataFrame({
        "AAPL": [0.10, 0.10],
        "MSFT": [0.10, 0.10]
    })

    pd.testing.assert_frame_equal(
        returns.reset_index(drop=True),
        expected
    )


def test_annualized_returns_positive():
    returns = pd.DataFrame({
        "AAPL": [0.01, 0.02, 0.01],
        "MSFT": [0.02, 0.01, 0.02]
    })

    annualized = annualize_returns(returns, periods_per_year=252)

    assert (annualized > 0).all()
