import numpy as np
from finance.optimization import monte_carlo_optimization, generate_efficient_frontier
from finance.insights import generate_insights

from backend.app.services.market_data import fetch_price_history
from backend.app.services.statistics import (
    compute_returns,
    compute_covariance_matrix,
    compute_correlation_matrix
)


def analyze_portfolio(data):
    tickers = [h.ticker for h in data.holdings]

    # 1. Fetch prices
    prices = fetch_price_history(tickers)
    
    print(f"DEBUG: User Tickers: {tickers}")
    print(f"DEBUG: Prices Columns: {prices.columns.tolist()}")
    
    # Ensure alignment: Reindex prices to match user ticker order
    prices = prices[tickers]

    # 2. Compute statistics
    returns = compute_returns(prices)
    covariance_matrix = compute_covariance_matrix(returns)
    correlation_matrix = compute_correlation_matrix(returns)

    expected_returns = returns.mean().values * 252
    weights = np.array([h.weight for h in data.holdings])

    # 3. Optimize
    result = monte_carlo_optimization(
        expected_returns,
        covariance_matrix.values,
        risk_free_rate=data.risk_free_rate
    )

    # 4. Insights
    if not result:
        from fastapi import HTTPException
        raise HTTPException(
            status_code=400,
            detail="Optimization failed. Could not find a valid portfolio."
        )

    insights = generate_insights(
        weights=result["weights"],
        expected_returns=expected_returns,
        covariance_matrix=covariance_matrix.values,
        correlation_matrix=correlation_matrix,
        asset_names=tickers
    )

    frontier = generate_efficient_frontier(
        expected_returns=expected_returns,
        covariance_matrix=covariance_matrix.values,
    )

    return {
        "weights": result["weights"].tolist(),
        "expected_return": result["return"],
        "volatility": result["volatility"],
        "sharpe": result["sharpe"],
        "insights": insights,
        "covariance_matrix": covariance_matrix.values.tolist(),
        "efficient_frontier": frontier,
    }
