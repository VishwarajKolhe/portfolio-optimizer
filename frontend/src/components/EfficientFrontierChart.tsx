import {
    LineChart,
    Line,
    XAxis,
    YAxis,
    Tooltip,
    ResponsiveContainer,
    Scatter,
    CartesianGrid,
} from "recharts";

export default function EfficientFrontierChart({
    frontier,
    optimalRisk,
    optimalReturn,
}: {
    frontier: { risks: number[]; returns: number[] };
    optimalRisk: number;
    optimalReturn: number;
}) {
    const data = frontier.risks.map((risk, i) => ({
        risk,
        return: frontier.returns[i],
    }));

    return (
        <div className="bg-white p-4 rounded shadow">
            <h3 className="font-semibold mb-4">Efficient Frontier</h3>

            <ResponsiveContainer width="100%" height={300}>
                <LineChart data={data}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis
                        dataKey="risk"
                        tickFormatter={(v) => `${(v * 100).toFixed(1)}%`}
                        name="Risk"
                    />
                    <YAxis
                        tickFormatter={(v) => `${(v * 100).toFixed(1)}%`}
                        name="Return"
                    />
                    <Tooltip
                        formatter={(v: number) => `${(v * 100).toFixed(2)}%`}
                    />
                    <Line
                        type="monotone"
                        dataKey="return"
                        stroke="#2563eb"
                        dot={false}
                    />

                    {/* Optimal Portfolio */}
                    <Scatter
                        data={[{ risk: optimalRisk, return: optimalReturn }]}
                        fill="#dc2626"
                    />
                </LineChart>
            </ResponsiveContainer>
        </div>
    );
}
