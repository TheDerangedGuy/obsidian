import streamlit as st
import pandas as pd
import os
import yfinance as yf
import numpy as np

# --- PAGE CONFIG ---
st.set_page_config(page_title="OBSIDIAN | ARCHITECT", layout="wide")

# --- CUSTOM CSS: STRICT PROFESSIONAL THEME ---
st.markdown("""
    <style>
    /* Global White Theme */
    .stApp {
        background-color: #FFFFFF;
        color: #000000;
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
    }
    
    /* Sidebar Styling - Light Gray */
    [data-testid="stSidebar"] {
        background-color: #F5F5F5;
        border-right: 1px solid #E0E0E0;
    }
    
    /* Metrics - Sharp Black */
    div[data-testid="stMetricValue"] {
        color: #000000 !important;
        font-weight: 700;
    }
    div[data-testid="stMetricLabel"] {
        color: #555555 !important;
        font-size: 0.9rem;
    }
    
    /* Headers - Uppercase & Clean */
    h1, h2, h3 {
        color: #000000 !important;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    /* Tabs - Minimalist */
    button[data-baseweb="tab"] {
        color: #333333;
        font-weight: 600;
        background-color: transparent;
        border-radius: 0px;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        color: #000000;
        border-bottom: 2px solid #000000;
    }
    
    /* Remove default top padding */
    .block-container {
        padding-top: 2rem;
    }
    </style>
    """, unsafe_allow_html=True)

try:
    # --- HEADER ---
    st.title("OBSIDIAN // SYSTEM ARCHITECT MUHAMMAD")
    st.markdown("---")

    # --- SIDEBAR ---
    st.sidebar.markdown("### SYSTEM CONTROL")
    ticker_input = st.sidebar.text_input("ASSET TICKER", value="INFY.NS").upper().strip()
    
    # Toggle
    data_mode = st.sidebar.radio("DATA SOURCE", ["DAILY (STRATEGIC)", "LIVE (1 MINUTE)"])
    
    if st.sidebar.button("FORCE REFRESH"):
        st.rerun()

    # --- LIVE TICKER ---
    if ticker_input:
        try:
            live_data = yf.Ticker(ticker_input).fast_info
            current_price = live_data['last_price']
            prev_close = live_data['previous_close']
            
            if current_price and prev_close:
                change = current_price - prev_close
                pct = (change / prev_close) * 100
                st.sidebar.metric(
                    label="MARKET PRICE", 
                    value=f"₹{current_price:,.2f}", 
                    delta=f"{pct:.2f}%"
                )
        except:
            st.sidebar.write("STATUS: OFFLINE")

    # --- DATA LOADER ---
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    def load_analytics(ticker, mode):
        folder = "daily" if "DAILY" in mode else "INTRADAY"
        path = os.path.join(base_dir, "data", "processed", folder, f"{ticker}_ANALYTICS.csv")
        return pd.read_csv(path, index_col=0, parse_dates=True) if os.path.exists(path) else None

    df = load_analytics(ticker_input, data_mode)

    # --- MAIN INTERFACE ---
    tab1, tab2, tab3 = st.tabs(["TECHNICAL ANALYSIS", "RISK PROFILE", "ALGO SCANNER"])

    # === TAB 1: TECHNICALS ===
    with tab1:
        if df is not None:
            st.markdown(f"#### PRICE ACTION // {data_mode}")
            
            ma_col = 'SMA_50' if 'DAILY' in data_mode else 'SMA_20'
            cols = ['Close']
            if ma_col in df.columns: cols.append(ma_col)
                
            st.line_chart(df[cols], height=400)
            
            # Text-Only Signal
            if ma_col in df.columns:
                price = df['Close'].iloc[-1]
                ma = df[ma_col].iloc[-1]
                st.markdown("#### SIGNAL STATE")
                if price > ma:
                    st.markdown(f":green[**BULLISH**] (PRICE > {ma_col})")
                else:
                    st.markdown(f":red[**BEARISH**] (PRICE < {ma_col})")
        else:
            st.markdown(f"**NO DATA FOUND FOR {ticker_input} ({data_mode})**")
            st.caption("Execute backend scripts to populate data.")

    # === TAB 2: RISK ===
    with tab2:
        if df is not None:
            st.markdown("#### VOLATILITY METRICS")
            
            if 'Daily_Return' not in df.columns:
                 df['Daily_Return'] = df['Close'].pct_change() * 100
            
            valid = df['Daily_Return'].dropna()
            
            if not valid.empty:
                var_95 = np.percentile(valid, 5)
                std_dev = valid.std()
                
                c1, c2, c3 = st.columns(3)
                c1.metric("VOLATILITY (STD)", f"{std_dev:.2f}%")
                c2.metric("VAR (95%)", f"{var_95:.2f}%")
                c3.metric("RANGE", f"{valid.max() - valid.min():.2f}%")

                st.markdown("#### DISTRIBUTION OF RETURNS")
                hist_counts, bin_edges = np.histogram(valid, bins=25)
                clean_labels = [f"{edge:.1f}%" for edge in bin_edges[:-1]]
                hist_df = pd.DataFrame({"Frequency": hist_counts}, index=clean_labels)
                st.bar_chart(hist_df, height=250)
            else:
                st.write("Insufficient data.")
        else:
            st.write("No data loaded.")

    # === TAB 3: ALGO SCANNER ===
    with tab3:
        st.markdown("#### DAILY MARKET SCAN")
        
        scan_path = os.path.join(base_dir, "data", "market_scan_results.csv")
        if os.path.exists(scan_path):
            scan_df = pd.read_csv(scan_path)
            top = scan_df.iloc[0]
            
            # Top Pick Card
            st.info("SYSTEM TOP PICK")
            
            k1, k2, k3, k4 = st.columns(4)
            k1.metric("ASSET", top['Ticker'])
            k2.metric("PRICE", f"₹{top['Price']:.2f}")
            k3.metric("ALGO SCORE", f"{top['Algo_Score']:.4f}")
            k4.metric("TARGET", f"₹{top['Target']:.2f}")

            st.markdown("#### TRADE PLAN")
            st.markdown(f"**TARGET:** :green[₹{top['Target']:.2f}]")
            st.markdown(f"**ENTRY:** ₹{top['Price']:.2f}")
            st.markdown(f"**STOP:** :red[₹{top['Stop_Loss']:.2f}]")

            st.markdown("---")
            st.markdown("#### FULL RANKING")
            st.dataframe(scan_df[['Ticker', 'Price', 'Algo_Score', 'Volatility']].head(10), use_container_width=True)
            
        else:
            st.markdown("**SCANNER RESULTS PENDING**")

except Exception as e:
    st.error(f"SYSTEM ERROR: {e}")
