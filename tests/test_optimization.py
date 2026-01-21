import numpy as np

from finance.optimization import (
    generate_random_weights,
    monte_carlo_optimization
)


def test_random_weights_sum_to_one():
    weights = generate_random_weights(5)
    assert np.isclose(weights.sum(), 1.0)
    assert (weights >= 0).all()


def test_monte_carlo_returns_valid_result():
    expected_returns = np.array([0.1, 0.12, 0.08])
    cov = np.array([
        [0.04, 0.01, 0.00],
        [0.01, 0.09, 0.02],
        [0.00, 0.02, 0.03]
    ])

    result = monte_carlo_optimization(expected_returns, cov, n_simulations=1000)

    assert "weights" in result
    assert "sharpe" in result
    assert np.isclose(result["weights"].sum(), 1.0)
