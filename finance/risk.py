import pandas as pd
import numpy as np


def compute_volatility(returns: pd.DataFrame) -> pd.Series:
    """
    Compute volatility (standard deviation) of asset returns.

    Parameters
    ----------
    returns : pd.DataFrame
        DataFrame of periodic returns.

    Returns
    -------
    pd.Series
        Volatility per asset.
    """

    if not isinstance(returns, pd.DataFrame):
        raise TypeError("Returns must be a pandas DataFrame")

    if returns.empty:
        raise ValueError("Returns DataFrame is empty")

    return returns.std()


def compute_covariance_matrix(returns: pd.DataFrame) -> pd.DataFrame:
    """
    Compute covariance matrix of asset returns.

    Parameters
    ----------
    returns : pd.DataFrame
        DataFrame of periodic returns.

    Returns
    -------
    pd.DataFrame
        Covariance matrix.
    """

    if not isinstance(returns, pd.DataFrame):
        raise TypeError("Returns must be a pandas DataFrame")

    if returns.empty:
        raise ValueError("Returns DataFrame is empty")

    return returns.cov()


def compute_correlation_matrix(returns: pd.DataFrame) -> pd.DataFrame:
    """
    Compute correlation matrix of asset returns.

    Parameters
    ----------
    returns : pd.DataFrame
        DataFrame of periodic returns.

    Returns
    -------
    pd.DataFrame
        Correlation matrix.
    """

    if not isinstance(returns, pd.DataFrame):
        raise TypeError("Returns must be a pandas DataFrame")

    if returns.empty:
        raise ValueError("Returns DataFrame is empty")

    return returns.corr()
