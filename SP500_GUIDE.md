# 🚀 Hướng dẫn chạy FinLab với dữ liệu S&P 500

## 📊 Dữ liệu mới
- **S&P 500 Index** (^GSPC)
- **Dow Jones** (^DJI) 
- **NASDAQ** (^IXIC)
- **20 cổ phiếu lớn**: AAPL, MSFT, GOOGL, AMZN, TSLA, META, NVDA, v.v.

## ⚡ Chạy nhanh

### 1. Test tải dữ liệu trước
```bash
python test_data.py
```

### 2. Tải dữ liệu đầy đủ
```bash
python -m src.ingest
```

### 3. Chạy ứng dụng
```bash
streamlit run app/app.py
```

## 📈 Tính năng mới

### Overview Tab
- ✅ Hiển thị tên đẹp: "S&P 500 (^GSPC)" thay vì chỉ "^GSPC"
- ✅ Thống kê đầy đủ: giá cao nhất, thấp nhất, gần nhất
- ✅ Charts tương tác với Plotly

### EDA Tab  
- ✅ Phân tích returns cho từng ticker
- ✅ Thống kê mô tả chi tiết
- ✅ Biểu đồ phân phối

### Backtest Tab
- ✅ Test strategies với dữ liệu thật
- ✅ SMA Crossover & Mean Reversion
- ✅ Metrics: CAGR, Sharpe, MaxDD

### Signals Tab
- ✅ Trading signals với SMA crossover
- ✅ Lịch sử tín hiệu giao dịch

### Chatbot Tab
- ✅ RAG system với knowledge base
- ✅ Hỏi đáp về phương pháp tài chính

## 🔧 Troubleshooting

### Nếu không tải được dữ liệu:
1. Kiểm tra kết nối internet
2. Chạy `python test_data.py` để test
3. Nếu vẫn lỗi, app sẽ tự động dùng sample data

### Nếu lỗi import:
```bash
pip install yfinance pandas plotly streamlit
```

## 📊 Dữ liệu mẫu
- **Period**: 5 năm (có thể thay đổi trong `src/ingest.py`)
- **Format**: Parquet files
- **Update**: Chạy lại `python -m src.ingest` để cập nhật

## 🎯 Kết quả mong đợi
- Charts đẹp với dữ liệu thật S&P 500
- Backtest với performance thực tế
- Trading signals có ý nghĩa
- RAG chatbot hoạt động với knowledge base

**🎊 Enjoy your FinLab with real S&P 500 data!**
