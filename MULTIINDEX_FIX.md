# 🔧 Sửa lỗi MultiIndex trong dữ liệu

## 🚨 Vấn đề
Dữ liệu có cấu trúc MultiIndex phức tạp:
```
["('Date', '')", "('Close', '^GSPC')", "('High', '^GSPC')", ...]
```

Điều này xảy ra khi yfinance tải nhiều tickers cùng lúc và tạo ra MultiIndex columns.

## ⚡ Sửa nhanh

### Cách 1: Reset dữ liệu (Khuyến nghị)
```bash
python reset_data.py
```

### Cách 2: Xóa và tải lại thủ công
```bash
# Xóa dữ liệu cũ
rm data/processed/prices.parquet

# Tải dữ liệu mới
python -m src.ingest
```

### Cách 3: Sử dụng script fix
```bash
python fix_data.py
```

## 🔧 Những gì đã sửa

### ✅ Code mới:
- **Tải từng ticker riêng biệt** thay vì tất cả cùng lúc
- **Reset index** để có cột Date đúng
- **Chọn cột cần thiết** để tránh MultiIndex
- **Kiểm tra MultiIndex** trong validation

### ✅ Cấu trúc dữ liệu mới:
```
Date        | Open  | High  | Low   | Close | Volume | Ticker | Name
2023-01-01  | 100   | 105   | 99    | 103   | 1000   | ^GSPC  | S&P 500
2023-01-02  | 103   | 107   | 102   | 106   | 1200   | ^GSPC  | S&P 500
```

## 🚀 Sau khi sửa:
```bash
streamlit run app/app.py
```

## 📊 Kết quả mong đợi:
- ✅ **Cấu trúc dữ liệu đơn giản**
- ✅ **Không còn MultiIndex**
- ✅ **Charts hoạt động bình thường**
- ✅ **Backtest chạy được**

## 🔍 Kiểm tra:
```python
import pandas as pd
df = pd.read_parquet("data/processed/prices.parquet")
print("Columns:", df.columns.tolist())
print("Shape:", df.shape)
print("Sample:", df.head())
```

**🎯 Chạy `python reset_data.py` để sửa tự động!**
