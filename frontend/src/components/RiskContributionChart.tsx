import { BarChart, Bar, XAxis, YAxis, Tooltip } from "recharts";

interface RiskContributionChartProps {
  weights: number[];
  covariance: number[][];
}

export default function RiskContributionChart({
  weights,
  covariance,
}: RiskContributionChartProps) {

  // ---- BASIC SAFETY ----
  if (
    !weights ||
    !covariance ||
    weights.length === 0 ||
    covariance.length === 0
  ) {
    return null;
  }

  const n = Math.min(weights.length, covariance.length);

  // ---- PORTFOLIO VARIANCE ----
  let portfolioVariance = 0;

  for (let i = 0; i < n; i++) {
    if (!covariance[i]) continue;

    for (let j = 0; j < n; j++) {
      const cij = covariance[i][j];
      if (typeof cij !== "number") continue;

      portfolioVariance += weights[i] * cij * weights[j];
    }
  }

  if (portfolioVariance <= 0 || isNaN(portfolioVariance)) {
    return null;
  }

  const portfolioVol = Math.sqrt(portfolioVariance);

  // ---- ABSOLUTE RISK CONTRIBUTIONS ----
  const absoluteContributions: number[] = [];

  for (let i = 0; i < n; i++) {
    if (!covariance[i]) continue;

    let marginalRisk = 0;
    for (let j = 0; j < n; j++) {
      const cij = covariance[i][j];
      if (typeof cij !== "number") continue;

      marginalRisk += cij * weights[j];
    }

    const absContribution = weights[i] * marginalRisk;
    absoluteContributions.push(absContribution);
  }

  // ---- NORMALIZE TO % OF TOTAL RISK ----
  const totalRisk = absoluteContributions.reduce((a, b) => a + b, 0);

  if (totalRisk <= 0) {
    return null;
  }

  const chartData = absoluteContributions.map((val, i) => ({
    name: `Asset ${i + 1}`,
    value: Number(((val / totalRisk) * 100).toFixed(2)),
  }));

  // ---- RENDER ----
  return (
    <div className="bg-white p-4 rounded shadow">
      <h3 className="font-semibold mb-4">Risk Contribution (%)</h3>

      <BarChart width={500} height={300} data={chartData}>
        <XAxis dataKey="name" />
        <YAxis unit="%" />
        <Tooltip formatter={(v) => `${v}%`} />
        <Bar dataKey="value" fill="#dc2626" />
      </BarChart>
    </div>
  );
}
