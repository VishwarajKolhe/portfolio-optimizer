import yfinance as yf
import pandas as pd
import requests_cache

import numpy as np

# Enable caching to avoid Yahoo Finance rate limits
# This creates a 'finance_cache.sqlite' file to store responses
requests_cache.install_cache('finance_cache_v2', expire_after=86400) # 24 hours


def generate_mock_prices(tickers: list[str], period: str = "1y") -> pd.DataFrame:
    """
    Generates synthetic price data using Geometric Brownian Motion.
    Used when external API limits are hit.
    """
    print(f"⚠️  Generating MOCK DATA for {tickers} (API Failed) ⚠️")
    
    # 252 trading days usually
    days = 252
    dates = pd.date_range(end=pd.Timestamp.now(), periods=days, freq="B")
    
    mock_data = {}
    
    for ticker in tickers:
        # Seed the random number generator based on the ticker name
        # This ensures 'AAPL' always gets the same 'random' data, making it reproducible
        np.random.seed(sum(ord(c) for c in ticker))
        
        # Start at 100, drift 5% (annual), vol 15% (annual)
        prices = [100.0]
        daily_drift = 0.05 / days
        daily_vol = 0.15 / np.sqrt(days)
        
        for _ in range(days - 1):
            change = np.random.normal(daily_drift, daily_vol) 
            prices.append(prices[-1] * (1 + change))
        
        mock_data[ticker] = prices
        
    df = pd.DataFrame(mock_data, index=dates)
    return df


def fetch_price_history(
    tickers: list[str],
    period: str = "1y",
    interval: str = "1d"
) -> pd.DataFrame:
    """
    Fetch adjusted close prices for given tickers.
    Uses cached data if available.
    Falls back to MOCK DATA if API fails (rate limit).
    """
    try:
        data = yf.download(
            tickers,
            period=period,
            interval=interval,
            auto_adjust=True,
            progress=False
        )

        # Single ticker edge case
        if len(tickers) == 1:
            prices = data["Close"].to_frame(tickers[0]).copy()
        else:
            prices = data["Close"].copy()

        if prices.empty:
            raise ValueError("Empty data returned")
            
        prices.dropna(inplace=True)

        if prices.empty:
            raise ValueError("Empty data after cleaning")
            
        return prices

    except Exception as e:
        print(f"Error fetching data: {e}")
        return generate_mock_prices(tickers, period)
