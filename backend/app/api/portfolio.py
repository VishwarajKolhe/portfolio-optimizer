from fastapi import APIRouter
from backend.app.schemas import PortfolioRequest, OptimizationResponse
from backend.app.services.portfolio_service import analyze_portfolio

router = APIRouter()


@router.post("/optimize", response_model=OptimizationResponse)
def optimize_portfolio(request: PortfolioRequest):
    print(" analyze_portfolio CALLED ")
    return analyze_portfolio(request)
