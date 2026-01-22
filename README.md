

# Investment Portfolio Optimizer

A **full-stack portfolio optimization system** that helps investors construct an optimal asset allocation using **modern portfolio theory**, **risk analysis**, and **interactive visualizations**.

Built with **FastAPI**, **NumPy**, **Pandas**, **React**, and **Recharts**.

---

## Features

### Portfolio Optimization

* Mean–Variance Optimization (Markowitz)
* Sharpe Ratio maximization
* Weight constraints to prevent extreme allocations
* Regularization to reduce concentration risk

### Risk Analytics

* Portfolio volatility calculation
* Asset-level risk contribution analysis
* Correlation and covariance modeling

### Efficient Frontier

* Monte Carlo simulation of thousands of portfolios
* Visualization of risk vs return
* Highlighting the optimal portfolio on the frontier

### Insights Engine

* Identifies over-concentration risk
* Flags redundant highly correlated assets
* Generates actionable portfolio improvement suggestions

### Robust Data Handling

* Automatic fallback to synthetic market data if live data is unavailable
* Graceful handling of API rate limits

---

## System Architecture

```
portfolio-optimizer/
│
├── finance/                  # Core financial logic
│   ├── optimization.py       # Monte Carlo optimization & efficient frontier
│   ├── risk.py               # Volatility & risk metrics
│   ├── returns.py            # Return calculations
│   └── insights.py           # Portfolio insights engine
│
├── backend/
│   └── app/
│       ├── api/              # FastAPI routes
│       ├── services/         # Business logic
│       ├── schemas.py        # API schemas
│       └── main.py           # FastAPI entry point
│
├── frontend/
│   ├── src/
│   │   ├── api/              # API client
│   │   ├── components/       # UI components & charts
│   │   └── App.tsx
│
└── README.md
```

---

## Visualizations

* **Optimal Allocation Chart**
* **Risk Contribution Bar Chart**
* **Efficient Frontier Curve**
* **Key Metrics Dashboard**

  * Expected Return
  * Volatility
  * Sharpe Ratio

---

## Tech Stack

### Backend

* Python 3
* FastAPI
* NumPy
* Pandas

### Frontend

* React (TypeScript)
* Vite
* Tailwind CSS
* Recharts

---

## How to Run Locally

### Clone the Repository

```bash
git clone https://github.com/<your-username>/portfolio-optimizer.git
cd portfolio-optimizer
```

---

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

API Docs (Swagger):

```
http://127.0.0.1:8000/docs
```

---

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend App:

```
http://localhost:5173
```

---

## Example API Request

```json
{
  "holdings": [
    { "ticker": "AAPL", "weight": 0.5 },
    { "ticker": "MSFT", "weight": 0.5 }
  ],
  "risk_free_rate": 0.03
}
```

---

## Key Learnings

* Practical challenges of unconstrained optimization
* Importance of covariance quality in portfolio construction
* Trade-offs between return maximization and risk control
* Full-stack integration of quantitative finance models

---

## Future Enhancements

* Risk Parity Optimization
* Historical performance backtesting
* Ledoit-Wolf covariance shrinkage
* Asset-level explanation tooltips
* Deployment with Docker

---

## Author

**Vishwaraj Kolhe**
Computer Science / Engineering
Interest Areas: Backend Systems, Full-Stack Development

---

## Disclaimer

This project is for **educational purposes only** and does **not constitute financial advice**.
