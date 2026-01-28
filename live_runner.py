import time
import sys
import os
from datetime import datetime

# Path Setup
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.market_data import fetch_intraday_data
from backend.analytics import process_intraday_data

# LIVE WATCHLIST (Keep this small for speed, e.g., 5-10 stocks)
watchlist = ["RELIANCE.NS", "HDFCBANK.NS", "INFY.NS", "ZOMATO.NS", "TCS.NS"]

def run_heartbeat():
    print("💎 OBSIDIAN LIVE ENGINE: ONLINE")
    print(f"Tracking: {watchlist}")
    print("Press CTRL+C to stop.")
    
    cycle_count = 1
    
    while True:
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"\n--- [CYCLE {cycle_count} @ {timestamp}] SYNCING MARKETS ---")
        
        for ticker in watchlist:
            fetch_intraday_data(ticker)
            process_intraday_data(ticker)
        
        print(">> SLEEPING 60 SECONDS (Rate Limit Protection)...")
        time.sleep(60) 
        cycle_count += 1

if __name__ == "__main__":
    run_heartbeat()