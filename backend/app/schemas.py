from pydantic import BaseModel
from typing import List


class Holding(BaseModel):
    ticker: str
    weight: float


class PortfolioRequest(BaseModel):
    holdings: List[Holding]
    expected_returns: List[float] = None
    covariance_matrix: List[List[float]] = None
    correlation_matrix: List[List[float]] = None
    risk_free_rate: float = 0.0


class OptimizationResponse(BaseModel):
    weights: List[float]
    expected_return: float
    volatility: float
    sharpe: float
    insights: list
    covariance_matrix: List[List[float]]
    efficient_frontier: dict = None
