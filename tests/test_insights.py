import numpy as np
import pandas as pd

from finance.insights import (
    concentration_insight,
    redundancy_insight
)


def test_concentration_insight_detects_high_risk():
    weights = np.array([0.8, 0.2])
    cov = np.array([
        [0.09, 0.01],
        [0.01, 0.01]
    ])
    assets = ["AAPL", "BOND"]

    insights = concentration_insight(weights, cov, assets, threshold=0.5)

    assert len(insights) == 1
    assert insights[0]["asset"] == "AAPL"


def test_redundancy_insight_detects_high_correlation():
    corr = pd.DataFrame(
        [[1.0, 0.9],
         [0.9, 1.0]],
        columns=["AAPL", "MSFT"],
        index=["AAPL", "MSFT"]
    )

    insights = redundancy_insight(corr, threshold=0.8)

    assert len(insights) == 1
    assert "AAPL" in insights[0]["assets"]
