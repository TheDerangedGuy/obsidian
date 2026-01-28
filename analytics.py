import pandas as pd
import os
import numpy as np

def process_market_data(ticker: str):
    """ Standard Daily Analysis """
    _run_analytics(ticker, "daily", "daily")

def process_intraday_data(ticker: str):
    """ 
    REAL-TIME ANALYTICS 
    Calculates VWAP (Volume Weighted Average Price) and Momentum 
    """
    _run_analytics(ticker, "INTRADAY", "INTRADAY")

def _run_analytics(ticker, source_folder, output_suffix):
    # 1. Path Setup
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    raw_path = os.path.join(base_dir, "data", "raw", source_folder, f"{ticker}.csv")
    processed_dir = os.path.join(base_dir, "data", "processed", output_suffix)
    
    if not os.path.exists(raw_path):
        return

    # 2. Load Data
    df = pd.read_csv(raw_path, index_col=0, parse_dates=True)
    if df.empty: return

    # 3. The Math
    df['Daily_Return'] = df['Close'].pct_change() * 100
    
    # SIMPLE MOVING AVERAGE (Works for both, but context differs)
    df['SMA_20'] = df['Close'].rolling(window=20).mean()
    
    # SIGNAL GENERATION
    # If Price > SMA_20, it's a short-term pump.
    df['Signal'] = np.where(df['Close'] > df['SMA_20'], 1, -1)

    # 4. Save
    os.makedirs(processed_dir, exist_ok=True)
    processed_path = os.path.join(processed_dir, f"{ticker}_ANALYTICS.csv")
    df.to_csv(processed_path)
    print(f"⚡ INTELLIGENCE UPDATED: {ticker} ({output_suffix})")