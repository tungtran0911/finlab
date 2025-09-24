import streamlit as st

st.set_page_config(page_title="FinLab", layout="wide")
st.title("FinLab – EDA, Backtest & RAG Chatbot")
st.write("Chọn các tab ở thanh bên trái (Pages).")

# Sidebar info
st.sidebar.markdown("## FinLab")
st.sidebar.markdown("""
**Các tính năng:**
- 📊 **Overview**: Xem dữ liệu giá
- 📈 **EDA**: Phân tích dữ liệu
- 🔄 **Backtest**: Test chiến lược
- 📡 **Signals**: Tín hiệu giao dịch
- 🤖 **Chatbot**: Hỏi đáp RAG
""")

st.sidebar.markdown("---")
st.sidebar.markdown("**Hướng dẫn:**")
st.sidebar.markdown("1. Chạy `make ingest` để tải dữ liệu")
st.sidebar.markdown("2. Chạy `make build-index` để build RAG")
st.sidebar.markdown("3. Chọn tab để khám phá")
