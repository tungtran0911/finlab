import streamlit as st
import pandas as pd
import os
import sys
from pathlib import Path

# Add paths for imports
sys.path.append('.')
sys.path.append('src')
sys.path.append('app')

try:
    from app.components.charts import line
except ImportError:
    from components.charts import line

st.header("📊 Overview")

DATA_DIR = Path("data/processed")
file = DATA_DIR/"prices.parquet" if (DATA_DIR/"prices.parquet").exists() else DATA_DIR/"sample.parquet"

if not file.exists():
    st.error("Chưa có dữ liệu. Hãy chạy: `make ingest`")
    st.stop()

df = pd.read_parquet(file)

# Kiểm tra cấu trúc dữ liệu
st.write("📊 Cấu trúc dữ liệu:", df.columns.tolist())
st.write("📈 Mẫu dữ liệu:", df.head())

# Tạo options với tên đẹp
if "Ticker" in df.columns:
    if "Name" in df.columns:
        ticker_options = {f"{row['Name']} ({row['Ticker']})": row['Ticker'] for _, row in df[['Ticker', 'Name']].drop_duplicates().iterrows()}
        ticker_display = list(ticker_options.keys())
    else:
        ticker_options = {t: t for t in sorted(df["Ticker"].unique())}
        ticker_display = list(ticker_options.keys())
else:
    st.error("❌ Dữ liệu không có cột 'Ticker'. Hãy chạy: `python -m src.ingest` để tải dữ liệu mới.")
    st.stop()

col1, col2 = st.columns([1, 3])

with col1:
    selected_display = st.selectbox("Chọn Ticker", ticker_display)
    t = ticker_options[selected_display]
    
    sub = df[df["Ticker"]==t]
    st.metric("Số ngày dữ liệu", len(sub))
    st.metric("Giá gần nhất", f"${sub['Close'].iloc[-1]:.2f}")
    
    # Thêm thống kê
    st.metric("Giá cao nhất", f"${sub['Close'].max():.2f}")
    st.metric("Giá thấp nhất", f"${sub['Close'].min():.2f}")

with col2:
    st.plotly_chart(line(sub, x="Date", y="Close", title=f"{selected_display} - Giá đóng cửa"), use_container_width=True)

st.subheader("Dữ liệu gần nhất")
st.dataframe(sub.tail(20))
