import numpy as np
import pandas as pd

from finance.portfolio import risk_contribution


def concentration_insight(
    weights: np.ndarray,
    covariance_matrix: np.ndarray,
    asset_names: list,
    threshold: float = 0.3
) -> list:
    """
    Detect high concentration risk in portfolio.

    Returns insights when an asset contributes more than `threshold`
    proportion of total portfolio risk.
    """

    insights = []

    rc = risk_contribution(weights, covariance_matrix)
    total_risk = rc.sum()

    for i, asset in enumerate(asset_names):
        contribution_pct = rc[i] / total_risk

        if contribution_pct > threshold:
            insights.append({
                "type": "reduce",
                "asset": asset,
                "reason": f"High risk concentration ({contribution_pct:.1%} of total risk)",
                "impact": "Reducing exposure may lower portfolio volatility"
            })

    return insights


def redundancy_insight(
    correlation_matrix: pd.DataFrame,
    threshold: float = 0.8
) -> list:
    """
    Detect highly correlated asset pairs.
    """

    insights = []
    assets = correlation_matrix.columns

    for i in range(len(assets)):
        for j in range(i + 1, len(assets)):
            corr = correlation_matrix.iloc[i, j]

            if corr >= threshold:
                insights.append({
                    "type": "redundancy",
                    "assets": (assets[i], assets[j]),
                    "reason": f"High correlation ({corr:.2f})",
                    "impact": "Holding both offers limited diversification"
                })

    return insights


def generate_insights(
    weights: np.ndarray,
    expected_returns: np.ndarray,
    covariance_matrix: np.ndarray,
    correlation_matrix: pd.DataFrame,
    asset_names: list
) -> list:
    """
    Generate all portfolio insights.
    """

    insights = []

    insights.extend(
        concentration_insight(weights, covariance_matrix, asset_names)
    )

    insights.extend(
        redundancy_insight(correlation_matrix)
    )

    return insights
