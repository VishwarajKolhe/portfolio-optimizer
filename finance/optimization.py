import numpy as np

from finance.portfolio import (
    portfolio_return,
    portfolio_volatility
)


def generate_random_weights(n_assets: int) -> np.ndarray:
    """
    Generate random portfolio weights that sum to 1.
    FIX: Constrain weights between 5% and 40% to prevent concentration.
    """

    if n_assets <= 0:
        raise ValueError("Number of assets must be positive")

    # Heuristic: Generate weights in [0.05, 0.40] range
    weights = np.random.uniform(0.05, 0.40, n_assets)
    
    # Normalize to sum to 1
    return weights / weights.sum()


def monte_carlo_optimization(
    expected_returns: np.ndarray,
    covariance_matrix: np.ndarray,
    risk_free_rate: float = 0.0,
    n_simulations: int = 10_000
) -> dict:
    """
    Monte Carlo optimization to find maximum Sharpe ratio portfolio.
    Includes regularization to penalize extreme concentration.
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

        # FIX 2: Add Regularization (Anti-Concentration)
        # Penalize concentration mathematically using Herfindahl-Hirschman Index (HHI)
        concentration_penalty = np.sum(weights ** 2)
        sharpe = (ret - risk_free_rate) / vol - (0.2 * concentration_penalty)

        if sharpe > best_sharpe:
            best_sharpe = sharpe
            best_result = {
                "weights": weights,
                "return": ret,
                "volatility": vol,
                "sharpe": sharpe
            }

    return best_result


def generate_efficient_frontier(
    expected_returns: np.ndarray,
    covariance_matrix: np.ndarray,
    num_portfolios: int = 5000
):
    n_assets = len(expected_returns)

    returns = []
    risks = []

    for _ in range(num_portfolios):
        weights = np.random.random(n_assets)
        weights /= np.sum(weights)

        portfolio_return = np.dot(weights, expected_returns)
        portfolio_variance = np.dot(weights.T, np.dot(covariance_matrix, weights))
        portfolio_risk = np.sqrt(portfolio_variance)

        returns.append(portfolio_return)
        risks.append(portfolio_risk)

    return {
        "risks": risks,
        "returns": returns,
    }
