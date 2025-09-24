import streamlit as st
import pandas as pd
import numpy as np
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

st.header("📈 EDA - Phân tích dữ liệu")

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

df = df.sort_values(["Ticker","Date"])
df["ret"] = df.groupby("Ticker")["Close"].pct_change()

t = st.selectbox("Chọn Ticker", sorted(df["Ticker"].unique()))
sub = df[df["Ticker"]==t].dropna()

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(line(sub, x="Date", y="ret", title=f"{t} - Daily Returns"), use_container_width=True)

with col2:
    st.plotly_chart(line(sub, x="Date", y="Close", title=f"{t} - Giá đóng cửa"), use_container_width=True)

st.subheader("Thống kê mô tả")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Mean Return", f"{sub['ret'].mean():.4f}")
    st.metric("Std Return", f"{sub['ret'].std():.4f}")

with col2:
    st.metric("Min Return", f"{sub['ret'].min():.4f}")
    st.metric("Max Return", f"{sub['ret'].max():.4f}")

with col3:
    st.metric("Skewness", f"{sub['ret'].skew():.4f}")
    st.metric("Kurtosis", f"{sub['ret'].kurtosis():.4f}")

st.write("Chi tiết thống kê:", sub["ret"].describe())
