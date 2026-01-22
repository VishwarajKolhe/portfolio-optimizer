import pandas as pd


def compute_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """
    Compute daily log returns
    """
    returns = prices.pct_change().dropna()
    return returns


def compute_covariance_matrix(returns: pd.DataFrame):
    """
    Annualized covariance matrix
    """
    return returns.cov() * 252


def compute_correlation_matrix(returns: pd.DataFrame):
    return returns.corr()
