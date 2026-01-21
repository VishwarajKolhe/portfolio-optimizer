import numpy as np
import pandas as pd

from finance.optimization import monte_carlo_optimization
from finance.insights import generate_insights



def analyze_portfolio(data):
    expected_returns = np.array(data.expected_returns)
    covariance_matrix = np.array(data.covariance_matrix)
    correlation_matrix = pd.DataFrame(
        data.correlation_matrix,
        columns=[h.ticker for h in data.holdings],
        index=[h.ticker for h in data.holdings]
    )

    asset_names = [h.ticker for h in data.holdings]

    result = monte_carlo_optimization(
        expected_returns,
        covariance_matrix,
        risk_free_rate=data.risk_free_rate
    )

    insights = generate_insights(
        weights=result["weights"],
        expected_returns=expected_returns,
        covariance_matrix=covariance_matrix,
        correlation_matrix=correlation_matrix,
        asset_names=asset_names
    )

    return {
        "weights": result["weights"].tolist(),
        "expected_return": result["return"],
        "volatility": result["volatility"],
        "sharpe": result["sharpe"],
        "insights": insights
    }
