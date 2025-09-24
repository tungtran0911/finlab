import streamlit as st
import pandas as pd
import sys
from pathlib import Path

# Add paths for imports
sys.path.append('.')
sys.path.append('src')
sys.path.append('app')

from backtest import sma_crossover, add_returns

try:
    from app.components.charts import line
except ImportError:
    from components.charts import line

st.header("📡 Signals - Tín hiệu giao dịch")

DATA_DIR = Path("data/processed")
file = DATA_DIR/"prices.parquet" if (DATA_DIR/"prices.parquet").exists() else DATA_DIR/"sample.parquet"

if not file.exists():
    st.error("Chưa có dữ liệu. Hãy chạy: `make ingest`")
    st.stop()

df = pd.read_parquet(file)

# Kiểm tra cấu trúc dữ liệu
if "Ticker" not in df.columns:
    st.error("❌ Dữ liệu không có cột 'Ticker'. Hãy chạy: `python -m src.ingest` để tải dữ liệu mới.")
    st.stop()

df = add_returns(df)

col1, col2 = st.columns(2)

with col1:
    ticker = st.selectbox("Chọn Ticker", sorted(df["Ticker"].unique()))
    s = st.number_input("Short SMA", 5, 100, 20, 5)

with col2:
    l = st.number_input("Long SMA", 20, 300, 50, 5)

sub = df[df["Ticker"]==ticker]
res = sma_crossover(sub, short=s, long=l)

# Tìm các tín hiệu thay đổi
signals = res.assign(sig_change=res["pos"].diff().fillna(0)).query("sig_change!=0")

st.subheader(f"Tín hiệu giao dịch cho {ticker}")

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(line(res, x="Date", y="Close", title=f"{ticker} - Giá và SMA"), use_container_width=True)

with col2:
    # Thêm SMA vào chart
    import plotly.graph_objects as go
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=res["Date"], y=res["Close"], mode='lines', name='Close'))
    fig.add_trace(go.Scatter(x=res["Date"], y=res[f"sma_{s}"], mode='lines', name=f'SMA {s}'))
    fig.add_trace(go.Scatter(x=res["Date"], y=res[f"sma_{l}"], mode='lines', name=f'SMA {l}'))
    fig.update_layout(title=f"{ticker} - SMA Crossover")
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Lịch sử tín hiệu")
if not signals.empty:
    st.dataframe(signals[["Date","Close","pos","sig_change"]].tail(20))
else:
    st.info("Không có tín hiệu thay đổi trong khoảng thời gian này")
