import sys
import os

# 1. Setup Path to find our backend modules
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from market_data import fetch_and_save_data
from analytics import process_market_data

def run_obsidian_pipeline(ticker: str):
    print(f"💎 OBSIDIAN PROTOCOL INITIATED: {ticker}")
    
    # Step 1: Ingestion
    print(">> STEP 1: Fetching Market Data...")
    raw_file = fetch_and_save_data(ticker)
    
    if raw_file:
        # Step 2: Intelligence
        print(">> STEP 2: Running Analytics Engine...")
        process_market_data(ticker)
        print(f"✅ COMPLETE. Check Dashboard for {ticker}.")
    else:
        print("❌ FAILED. Pipeline aborted.")

if __name__ == "__main__":
    # Ask user for input
    target = input("Enter Stock Ticker (e.g., TCS.NS, RELIANCE.NS): ").strip().upper()
    run_obsidian_pipeline(target)