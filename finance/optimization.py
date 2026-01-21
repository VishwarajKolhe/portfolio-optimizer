import numpy as np

from finance.portfolio import (
    portfolio_return,
    portfolio_volatility
)


def generate_random_weights(n_assets: int) -> np.ndarray:
    """
    Generate random portfolio weights that sum to 1.
    """

    if n_assets <= 0:
        raise ValueError("Number of assets must be positive")

    weights = np.random.random(n_assets)
    return weights / weights.sum()


def monte_carlo_optimization(
    expected_returns: np.ndarray,
    covariance_matrix: np.ndarray,
    risk_free_rate: float = 0.0,
    n_simulations: int = 10_000
) -> dict:
    """
    Monte Carlo optimization to find maximum Sharpe ratio portfolio.
    """

    n_assets = len(expected_returns)

    best_sharpe = -np.inf
    best_result = {}

    for _ in range(n_simulations):
        weights = generate_random_weights(n_assets)

        ret = portfolio_return(weights, expected_returns)
        vol = portfolio_volatility(weights, covariance_matrix)

        if vol == 0:
            continue

        sharpe = (ret - risk_free_rate) / vol

        if sharpe > best_sharpe:
            best_sharpe = sharpe
            best_result = {
                "weights": weights,
                "return": ret,
                "volatility": vol,
                "sharpe": sharpe
            }

    return best_result
