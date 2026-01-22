import axios from "axios";

const API_BASE = "http://127.0.0.1:8000";

export interface PortfolioRequest {
  holdings: { ticker: string; weight: number }[];
  expected_returns: number[];
  covariance_matrix: number[][];
  correlation_matrix: number[][];
  risk_free_rate: number;
}

export const optimizePortfolio = async (data: PortfolioRequest) => {
  const response = await axios.post(
    `${API_BASE}/portfolio/optimize`,
    data
  );
  return response.data;
};
