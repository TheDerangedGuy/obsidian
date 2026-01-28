import yfinance as yf
import os
import pandas as pd

def fetch_and_save_data(ticker: str, period: str = "1y", interval: str = "1d") -> str:
    """
    Standard Daily Data Fetcher (For long-term trends)
    """
    print(f"--- FETCHING DAILY: {ticker} ---")
    return _download_engine(ticker, period, interval, "daily")

def fetch_intraday_data(ticker: str) -> str:
    """
    REAL-TIME FETCH: Gets the last 1 day of data in 1-minute intervals.
    """
    print(f"--- ⚡ FETCHING LIVE (1m): {ticker} ---")
    # period='1d' means "today only", interval='1m' means "every minute"
    return _download_engine(ticker, period="5d", interval="1m", suffix="INTRADAY")

def _download_engine(ticker, period, interval, suffix):
    try:
        # Fetch with auto_adjust to get clean prices
        stock_data = yf.download(ticker, period=period, interval=interval, progress=False, auto_adjust=True)
        
        if stock_data.empty:
            print(f"ERROR: No data for {ticker}")
            return None

        # Force-Flatten Headers (Crucial for yfinance updates)
        if isinstance(stock_data.columns, pd.MultiIndex):
            stock_data.columns = stock_data.columns.get_level_values(0)

        # Standardize Columns
        stock_data.columns = [c.capitalize() for c in stock_data.columns] 

        # Save Path
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        # We save intraday data in a separate folder to avoid mixing with daily history
        save_dir = os.path.join(base_dir, "data", "raw", suffix)
        os.makedirs(save_dir, exist_ok=True)
        
        file_path = os.path.join(save_dir, f"{ticker}.csv")
        stock_data.to_csv(file_path)
        
        return file_path

    except Exception as e:
        print(f"CRITICAL FAILURE on {ticker}: {e}")
        return None