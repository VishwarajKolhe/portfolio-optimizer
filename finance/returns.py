import pandas as pd
import numpy as np


def validate_price_data(prices: pd.DataFrame) -> None:
    """
    Validate input price data before computing returns.

    Rules:
    - Must be a pandas DataFrame
    - Must have at least 2 rows
    - Prices must be positive
    - No column should be entirely NaN
    """

    if not isinstance(prices, pd.DataFrame):
        raise TypeError("Prices must be a pandas DataFrame")

    if prices.shape[0] < 2:
        raise ValueError("Price data must contain at least two rows")

    if prices.isnull().all().any():
        raise ValueError("One or more columns contain only NaN values")

    if (prices <= 0).any().any():
        raise ValueError("Prices must be strictly positive")


def compute_simple_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """
    Compute simple percentage returns from price data.

    Formula:
        R_t = (P_t - P_{t-1}) / P_{t-1}

    Parameters
    ----------
    prices : pd.DataFrame
        DataFrame of prices indexed by date.

    Returns
    -------
    pd.DataFrame
        DataFrame of simple returns.
    """

    validate_price_data(prices)

    returns = prices.pct_change()

    # Drop the first row (NaN due to pct_change)
    returns = returns.dropna(how="all")

    return returns


def annualize_returns(
    returns: pd.DataFrame,
    periods_per_year: int = 252
) -> pd.Series:
    """
    Annualize mean returns.

    Formula:
        (1 + mean_return) ^ periods_per_year - 1

    Parameters
    ----------
    returns : pd.DataFrame
        DataFrame of periodic returns.
    periods_per_year : int
        Number of periods per year (252 daily, 52 weekly, 12 monthly)

    Returns
    -------
    pd.Series
        Annualized return per asset.
    """

    if not isinstance(returns, pd.DataFrame):
        raise TypeError("Returns must be a pandas DataFrame")

    if returns.empty:
        raise ValueError("Returns DataFrame is empty")

    mean_returns = returns.mean()

    annualized = (1 + mean_returns) ** periods_per_year - 1

    return annualized
