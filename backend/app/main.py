from fastapi import FastAPI
from backend.app.api.portfolio import router as portfolio_router



app = FastAPI(title="Portfolio Optimizer API")

app.include_router(portfolio_router, prefix="/portfolio")
