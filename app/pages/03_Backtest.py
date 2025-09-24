import streamlit as st
import pandas as pd
import sys
from pathlib import Path

# Add paths for imports
sys.path.append('.')
sys.path.append('src')
sys.path.append('app')

from backtest import add_returns, sma_crossover, mean_reversion
from metrics import equity_metrics

try:
    from app.components.charts import line, equity_curve
except ImportError:
    from components.charts import line, equity_curve

st.header("🔄 Backtest - Test chiến lược")

DATA_DIR = Path("data/processed")
file = DATA_DIR/"prices.parquet" if (DATA_DIR/"prices.parquet").exists() else DATA_DIR/"sample.parquet"

if not file.exists():
    st.error("Chưa có dữ liệu. Hãy chạy: `make ingest`")
    st.stop()

df = pd.read_parquet(file).rename(columns={"Date":"Date"})

# Kiểm tra cấu trúc dữ liệu
if "Ticker" not in df.columns:
    st.error("❌ Dữ liệu không có cột 'Ticker'. Hãy chạy: `python -m src.ingest` để tải dữ liệu mới.")
    st.stop()

df = add_returns(df)

col1, col2 = st.columns(2)

with col1:
    strategy = st.selectbox("Chọn chiến lược", ["SMA Crossover","Mean Reversion"])
    ticker = st.selectbox("Chọn Ticker", sorted(df["Ticker"].unique()))

with col2:
    if strategy=="SMA Crossover":
        s = st.number_input("Short SMA", 5, 100, 50, 5)
        l = st.number_input("Long SMA", 20, 300, 200, 5)
    else:
        lb = st.number_input("Lookback", 5, 60, 20, 1)
        zt = st.number_input("Z-score entry", 0.5, 3.0, 1.0, 0.1)

sub = df[df["Ticker"]==ticker].copy()

if strategy=="SMA Crossover":
    res = sma_crossover(sub, short=s, long=l)
else:
    res = mean_reversion(sub, lookback=lb, z_entry=zt)

# Metrics
metrics = equity_metrics(res)
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("CAGR", f"{metrics['CAGR']:.2%}" if metrics['CAGR'] else "N/A")
with col2:
    st.metric("Sharpe Ratio", f"{metrics['Sharpe']:.2f}" if metrics['Sharpe'] else "N/A")
with col3:
    st.metric("Max Drawdown", f"{metrics['MaxDD']:.2%}" if metrics['MaxDD'] else "N/A")

# Charts
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(equity_curve(res, title=f"{ticker} - Equity Curve"), use_container_width=True)

with col2:
    st.plotly_chart(line(res, x="Date", y="pos", title="Position"), use_container_width=True)

st.subheader("Dữ liệu backtest")
st.dataframe(res[["Date","Close","pos","strat_ret","equity"]].tail(20))
