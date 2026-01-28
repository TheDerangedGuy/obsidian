import sys
import os
import time

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.market_data import fetch_and_save_data
from backend.analytics import process_market_data
from backend.ticker_loader import get_ticker_list
from backend.scanner import scan_market

tickers = get_ticker_list()
print(f"--- OBSIDIAN MASS UPDATE: {len(tickers)} ASSETS ---")

for i, stock in enumerate(tickers):
    print(f"[{i+1}/{len(tickers)}] Processing {stock}...")
    fetch_and_save_data(stock)
    process_market_data(stock)
    # Rate Limit Protection (Yahoo will ban you if you go too fast)
    # We sleep for 0.5 seconds between requests
    time.sleep(0.5)

print("\n>> RUNNING ALGO SCANNER...")
scan_market()
print("✅ SYSTEM UPDATE COMPLETE.")