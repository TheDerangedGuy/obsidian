import pandas as pd
import os
import glob

def scan_market():
    print("--- INITIATING MARKET SCAN ---")
    
    # Path setup
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    processed_dir = os.path.join(base_dir, "data", "processed")
    
    # Get all CSV files
    all_files = glob.glob(os.path.join(processed_dir, "*_ANALYTICS.csv"))
    
    results = []

    for file_path in all_files:
        try:
            # Extract Ticker from filename (e.g., "INFY.NS_ANALYTICS.csv" -> "INFY.NS")
            filename = os.path.basename(file_path)
            ticker = filename.replace("_ANALYTICS.csv", "")
            
            df = pd.read_csv(file_path, index_col=0, parse_dates=True)
            if df.empty: continue

            # --- THE ALGORITHM ---
            last_close = df['Close'].iloc[-1]
            sma_50 = df['SMA_50'].iloc[-1]
            daily_volatility = df['Daily_Return'].std()
            
            # 1. Trend Score (Is it going up?)
            # If Price is 5% above SMA, that's strong.
            trend_strength = (last_close - sma_50) / sma_50
            
            # 2. Risk Score (Is it safe?)
            # Lower volatility is better for "Safe" picks.
            risk_penalty = daily_volatility * 2 
            
            # 3. Final Algo Score
            # We want High Trend + Low Risk
            final_score = trend_strength - risk_penalty

            # 4. Generate Trade Plan
            stop_loss = last_close * (1 - (daily_volatility/100 * 2)) # 2 Std Dev down
            target_price = last_close * (1 + (daily_volatility/100 * 4)) # 4 Std Dev up (2:1 Ratio)

            results.append({
                "Ticker": ticker,
                "Price": last_close,
                "Trend_Strength": trend_strength,
                "Volatility": daily_volatility,
                "Algo_Score": final_score,
                "Stop_Loss": stop_loss,
                "Target": target_price
            })

        except Exception as e:
            print(f"Skipping {file_path}: {e}")

    # Convert to DataFrame and Rank
    scan_df = pd.DataFrame(results)
    
    # Save the "Leaderboard"
    scan_df = scan_df.sort_values(by="Algo_Score", ascending=False)
    save_path = os.path.join(base_dir, "data", "market_scan_results.csv")
    scan_df.to_csv(save_path, index=False)
    
    print(f"SCAN COMPLETE. Top Pick: {scan_df.iloc[0]['Ticker']}")
    return scan_df

if __name__ == "__main__":
    scan_market()