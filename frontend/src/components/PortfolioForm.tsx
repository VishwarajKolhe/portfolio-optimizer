import { useState } from "react";
import { optimizePortfolio } from "../api/portfolioApi";
import PortfolioResults from "./PortfolioResults";


export default function PortfolioForm() {
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  const handleOptimize = async () => {
    setLoading(true);

    const payload = {
      holdings: [
        { ticker: "AAPL", weight: 0.5 },
        { ticker: "MSFT", weight: 0.5 },
      ],
      expected_returns: [0.1, 0.12],
      covariance_matrix: [
        [0.04, 0.01],
        [0.01, 0.09],
      ],
      correlation_matrix: [
        [1, 0.9],
        [0.9, 1],
      ],
      risk_free_rate: 0.03,
    };

    try {
      const data = await optimizePortfolio(payload);
      setResult(data);
    } catch (err) {
      console.error(err);
      alert("API call failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white p-6 rounded shadow max-w-xl mx-auto">
      <button
        onClick={handleOptimize}
        disabled={loading}
        className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
      >
        {loading ? "Optimizing..." : "Optimize Portfolio"}
      </button>

      {result && <PortfolioResults data={result} />}

    </div>
  );
}
