import numpy as np


def validate_weights(weights: np.ndarray) -> None:
    """
    Validate portfolio weights.

    Rules:
    - Must be numpy array
    - Must sum to 1
    - Must be non-negative
    """

    if not isinstance(weights, np.ndarray):
        raise TypeError("Weights must be a numpy array")

    if not np.isclose(weights.sum(), 1.0):
        raise ValueError("Portfolio weights must sum to 1")

    if (weights < 0).any():
        raise ValueError("Portfolio weights must be non-negative")


def portfolio_return(weights: np.ndarray, expected_returns: np.ndarray) -> float:
    """
    Compute portfolio expected return.
    """

    validate_weights(weights)

    if not isinstance(expected_returns, np.ndarray):
        raise TypeError("Expected returns must be a numpy array")

    if weights.shape != expected_returns.shape:
        raise ValueError("Weights and returns must have same shape")

    return float(np.dot(weights, expected_returns))


def portfolio_volatility(weights: np.ndarray, covariance_matrix: np.ndarray) -> float:
    """
    Compute portfolio volatility.
    """

    validate_weights(weights)

    if not isinstance(covariance_matrix, np.ndarray):
        raise TypeError("Covariance matrix must be a numpy array")

    return float(np.sqrt(weights.T @ covariance_matrix @ weights))


def risk_contribution(weights: np.ndarray, covariance_matrix: np.ndarray) -> np.ndarray:
    """
    Compute risk contribution of each asset to portfolio volatility.
    """

    validate_weights(weights)

    portfolio_var = weights.T @ covariance_matrix @ weights
    marginal_contrib = covariance_matrix @ weights
    risk_contrib = weights * marginal_contrib / np.sqrt(portfolio_var)

    return risk_contrib
