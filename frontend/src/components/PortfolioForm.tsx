import { useState } from "react";
import { optimizePortfolio } from "../api/portfolioApi";
import PortfolioResults from "./PortfolioResults";

interface AssetInput {
  ticker: string;
  expectedReturn: number;
  weight: number;
}

export default function PortfolioForm() {
  const [assets, setAssets] = useState<AssetInput[]>([
    { ticker: "AAPL", expectedReturn: 0.10, weight: 0.5 },
    { ticker: "MSFT", expectedReturn: 0.12, weight: 0.5 },
  ]);

  const [riskFreeRate, setRiskFreeRate] = useState(0.03);
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  // ---- UPDATE ASSET FIELD ----
  const updateAsset = (
    index: number,
    field: keyof AssetInput,
    value: string | number
  ) => {
    const updated = [...assets];
    // @ts-ignore
    updated[index][field] = value;
    setAssets(updated);
  };

  // ---- ADD / REMOVE ASSET ----
  const addAsset = () => {
    setAssets([
      ...assets,
      { ticker: "", expectedReturn: 0.1, weight: 0.1 },
    ]);
  };

  const removeAsset = (index: number) => {
    setAssets(assets.filter((_, i) => i !== index));
  };

  // ---- OPTIMIZE ----
  const handleOptimize = async () => {
    // 0. Guardrail: Minimum Assets
    if (assets.length < 2) {
      alert("Please add at least 2 assets.");
      return;
    }

    // 1. Validate Inputs
    const hasInvalidInput = assets.some(a =>
      isNaN(a.expectedReturn) || isNaN(a.weight) || a.ticker.trim() === ""
    );

    if (hasInvalidInput) {
      alert("Please ensure all fields are filled with valid numbers.");
      return;
    }

    setLoading(true);

    // 2. Guardrail: Normalize Weights Automatically
    const totalWeight = assets.reduce((sum, a) => sum + a.weight, 0);

    if (totalWeight <= 0) {
      alert("Total weight must be greater than 0");
      setLoading(false);
      return;
    }

    const normalizedAssets = assets.map(a => ({
      ...a,
      weight: a.weight / totalWeight,
    }));

    const n = normalizedAssets.length;

    // TODO: Ideally, we should calculate covariance/correlation based on historical data.
    // For now, we are generating dummy matrices based on the number of assets.
    const covariance_matrix = Array.from({ length: n }, (_, i) =>
      Array.from({ length: n }, (_, j) => (i === j ? 0.04 : 0.01))
    );

    const correlation_matrix = Array.from({ length: n }, (_, i) =>
      Array.from({ length: n }, (_, j) => (i === j ? 1 : 0.3))
    );

    const payload = {
      holdings: normalizedAssets.map(a => ({
        ticker: a.ticker,
        weight: a.weight,
      })),
      risk_free_rate: riskFreeRate,
    };


    try {
      setResult(null); // Reset previous result
      const data = await optimizePortfolio(payload);
      setResult(data);
    } catch (err: any) {
      console.error(err);
      const errorMessage = err.response?.data?.detail || "Optimization failed. Check console.";
      alert(errorMessage);
    } finally {
      setLoading(false);
    }
  };


  return (
    <div className="space-y-6">
      {/* INPUT FORM */}
      <div className="bg-white p-6 rounded shadow space-y-4">
        <h2 className="text-lg font-semibold">Portfolio Inputs</h2>

        {/* Header Row */}
        <div className="grid grid-cols-4 gap-3 text-sm font-medium text-gray-600 mb-2">
          <span>Ticker</span>
          <span>Exp. Return</span>
          <span>Weight</span>
          <span>Action</span>
        </div>

        {assets.map((asset, i) => (
          <div key={i} className="grid grid-cols-4 gap-3 items-center">
            <input
              value={asset.ticker}
              onChange={(e) => updateAsset(i, "ticker", e.target.value)}
              placeholder="Ticker"
              className="border p-2 rounded"
            />
            <input
              type="number"
              step="0.01"
              value={asset.expectedReturn}
              onChange={(e) =>
                updateAsset(i, "expectedReturn", Number(e.target.value))
              }
              placeholder="0.10"
              className="border p-2 rounded"
            />
            <input
              type="number"
              step="0.01"
              value={asset.weight}
              onChange={(e) =>
                updateAsset(i, "weight", Number(e.target.value))
              }
              placeholder="0.5"
              className="border p-2 rounded"
            />
            <button
              onClick={() => removeAsset(i)}
              className="text-red-600 text-sm hover:text-red-800"
            >
              Remove
            </button>
          </div>
        ))}

        <button
          onClick={addAsset}
          className="text-blue-600 text-sm underline mt-2"
        >
          + Add Asset
        </button>

        <div className="mt-6 border-t pt-4">
          <label className="block text-sm font-medium mb-1">
            Risk-Free Rate (Annual)
          </label>
          <input
            type="number"
            step="0.01"
            value={riskFreeRate}
            onChange={(e) => setRiskFreeRate(Number(e.target.value))}
            className="border p-2 rounded w-32"
          />
        </div>

        <button
          onClick={handleOptimize}
          disabled={loading}
          className="w-full bg-blue-600 text-white font-semibold px-4 py-3 rounded mt-6 hover:bg-blue-700 transition-colors disabled:bg-blue-300"
        >
          {loading ? "Optimizing..." : "Optimize Portfolio"}
        </button>
      </div>

      {/* RESULTS */}
      {result && (
        <PortfolioResults
          data={result}
          assetNames={assets.map((a) => a.ticker)}
        />
      )}
    </div>
  );
}
