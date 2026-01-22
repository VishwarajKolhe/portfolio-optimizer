import PortfolioForm from "./components/PortfolioForm";

export default function App() {
  return (
    <div className="min-h-screen bg-gray-100 p-6">
      <h1 className="text-2xl font-bold mb-6 text-center">
        Investment Portfolio Optimizer
      </h1>
      <PortfolioForm />
    </div>
  );
}
