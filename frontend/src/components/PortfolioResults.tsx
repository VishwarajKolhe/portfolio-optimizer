import AllocationChart from "./AllocationChart";
import RiskContributionChart from "./RiskContributionChart";
import EfficientFrontierChart from "./EfficientFrontierChart";


interface Insight {
  type: string;
  asset?: string;
  assets?: string[];
  reason: string;
  impact: string;
}

interface PortfolioResultsProps {
  assetNames: string[];
  data: {
    weights: number[];
    expected_return: number;
    volatility: number;
    sharpe: number;
    insights: Insight[];
    covariance_matrix: number[][];
    efficient_frontier?: {
      risks: number[];
      returns: number[];
    };
  };
}

export default function PortfolioResults({ data, assetNames }: PortfolioResultsProps) {
  console.log("PortfolioResults data:", data);
  return (
    <div className="mt-6 space-y-6">
      {/* Metrics */}
      <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
        <Metric
          title="Expected Return"
          value={`${(data.expected_return * 100).toFixed(2)}%`}
        />
        <Metric
          title="Volatility"
          value={`${(data.volatility * 100).toFixed(2)}%`}
        />
        <Metric title="Sharpe Ratio" value={data.sharpe.toFixed(2)} />
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <AllocationChart weights={data.weights} />

        <div className="bg-white p-4 rounded shadow">
          <h3 className="font-semibold mb-2">Optimal Allocation</h3>
          <ul className="text-sm space-y-1">
            {data.weights.map((w, i) => (
              <li key={i}>
                {assetNames[i] || `Asset ${i + 1}`}: <strong>{(w * 100).toFixed(2)}%</strong>
              </li>
            ))}
          </ul>
        </div>
      </div>


      <RiskContributionChart
        weights={data.weights}
        covariance={data.covariance_matrix}
      />

      {/* Efficient Frontier */}
      {data.efficient_frontier && (
        <EfficientFrontierChart
          frontier={data.efficient_frontier}
          optimalRisk={data.volatility}
          optimalReturn={data.expected_return}
        />
      )}




      {/* Insights */}
      <div className="bg-white p-4 rounded shadow">
        <h3 className="font-semibold mb-2">Insights</h3>
        <ul className="space-y-3 text-sm">
          {data.insights.map((insight, idx) => (
            <li key={idx} className="border-l-4 border-blue-500 pl-3">
              <p className="font-medium">{insight.reason}</p>
              <p className="text-gray-600">{insight.impact}</p>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}

function Metric({ title, value }: { title: string; value: string }) {
  return (
    <div className="bg-white p-4 rounded shadow text-center">
      <p className="text-sm text-gray-500">{title}</p>
      <p className="text-xl font-bold">{value}</p>
    </div>
  );
}
