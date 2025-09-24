# 🔧 Hướng dẫn sửa lỗi KeyError: 'Ticker'

## 🚨 Vấn đề
Lỗi `KeyError: 'Ticker'` xảy ra vì dữ liệu hiện tại không có cột `Ticker`. Điều này có thể do:
- Dữ liệu cũ không có cột `Ticker`
- Chưa tải dữ liệu mới với S&P 500
- File dữ liệu bị lỗi

## ⚡ Sửa nhanh

### Cách 1: Chạy script tự động
```bash
python fix_data.py
```

### Cách 2: Tải dữ liệu thủ công
```bash
python -m src.ingest
```

### Cách 3: Test và tải
```bash
python test_data.py
python -m src.ingest
```

## 🔍 Kiểm tra dữ liệu

### Xem cấu trúc dữ liệu hiện tại:
```python
import pandas as pd
df = pd.read_parquet("data/processed/prices.parquet")
print("Columns:", df.columns.tolist())
print("Shape:", df.shape)
print("Sample:", df.head())
```

### Dữ liệu đúng phải có:
- ✅ `Date`: Ngày
- ✅ `Close`: Giá đóng cửa  
- ✅ `Ticker`: Mã cổ phiếu
- ✅ `Name`: Tên hiển thị (optional)

## 📊 Dữ liệu mới sẽ có:
- **S&P 500** (^GSPC)
- **Dow Jones** (^DJI)
- **NASDAQ** (^IXIC)
- **20 cổ phiếu lớn**: AAPL, MSFT, GOOGL, AMZN, TSLA, v.v.

## 🚀 Sau khi sửa:
```bash
streamlit run app/app.py
```

## 🔧 Troubleshooting

### Nếu vẫn lỗi:
1. Xóa file cũ: `rm data/processed/prices.parquet`
2. Tải lại: `python -m src.ingest`
3. Kiểm tra: `python fix_data.py`

### Nếu không tải được dữ liệu:
- Kiểm tra kết nối internet
- App sẽ tự động dùng sample data
- Vẫn có thể chạy được với demo

## ✅ Kết quả mong đợi:
- Charts đẹp với S&P 500
- Backtest với dữ liệu thật
- Trading signals có ý nghĩa
- Không còn lỗi KeyError

**🎯 Chạy `python fix_data.py` để sửa tự động!**
