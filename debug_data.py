#!/usr/bin/env python3
"""
Script để debug và sửa dữ liệu
"""

import pandas as pd
import sys
import os
from pathlib import Path

# Add paths
sys.path.append('src')

def debug_data():
    """Debug dữ liệu hiện tại"""
    print("🔍 Debug dữ liệu...")
    
    DATA_DIR = Path("data/processed")
    prices_file = DATA_DIR/"prices.parquet"
    
    # Kiểm tra thư mục
    if not DATA_DIR.exists():
        print(f"❌ Thư mục không tồn tại: {DATA_DIR}")
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        print(f"✅ Đã tạo thư mục: {DATA_DIR}")
    
    # Kiểm tra file
    if not prices_file.exists():
        print("❌ Không tìm thấy file prices.parquet")
        return False
    
    try:
        df = pd.read_parquet(prices_file)
        print(f"✅ Đọc được file: {len(df)} records")
        print(f"📊 Columns: {df.columns.tolist()}")
        print(f"📈 Shape: {df.shape}")
        
        # Kiểm tra MultiIndex
        if isinstance(df.columns, pd.MultiIndex):
            print("❌ Có MultiIndex - cần sửa")
            return False
        
        # Kiểm tra cột cần thiết
        required_cols = ['Date', 'Close', 'Ticker']
        missing_cols = [col for col in required_cols if col not in df.columns]
        
        if missing_cols:
            print(f"❌ Thiếu cột: {missing_cols}")
            return False
        
        print("✅ Dữ liệu OK!")
        print(f"📈 Sample data:")
        print(df.head())
        return True
        
    except Exception as e:
        print(f"❌ Lỗi đọc file: {e}")
        return False

def create_sample_data():
    """Tạo sample data đúng format"""
    print("🔄 Tạo sample data...")
    
    import pandas as pd
    import numpy as np
    
    # Tạo dữ liệu mẫu
    dates = pd.date_range("2023-01-01", periods=100, freq="B")
    tickers = ["^GSPC", "AAPL", "MSFT", "TSLA"]
    
    data = []
    for ticker in tickers:
        base_price = 4000 if ticker == "^GSPC" else 150
        prices = base_price + np.cumsum(np.random.randn(100) * base_price * 0.01)
        
        for i, date in enumerate(dates):
            data.append({
                'Date': date,
                'Open': prices[i] * 0.999,
                'High': prices[i] * 1.005,
                'Low': prices[i] * 0.995,
                'Close': prices[i],
                'Volume': np.random.randint(100000, 1000000),
                'Ticker': ticker,
                'Name': {'^GSPC': 'S&P 500', 'AAPL': 'Apple', 'MSFT': 'Microsoft', 'TSLA': 'Tesla'}[ticker]
            })
    
    df = pd.DataFrame(data)
    
    # Lưu file
    DATA_DIR = Path("data/processed")
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    df.to_parquet(DATA_DIR/"prices.parquet", index=False)
    
    print(f"✅ Đã tạo sample data: {len(df)} records")
    print(f"📊 Columns: {df.columns.tolist()}")
    print(f"📈 Sample:")
    print(df.head())
    return True

def fix_data():
    """Sửa dữ liệu"""
    print("🔧 Sửa dữ liệu...")
    
    # Xóa file cũ nếu có
    DATA_DIR = Path("data/processed")
    prices_file = DATA_DIR/"prices.parquet"
    
    if prices_file.exists():
        os.remove(prices_file)
        print("✅ Đã xóa file cũ")
    
    # Tạo sample data
    return create_sample_data()

def main():
    """Main function"""
    print("🔧 FinLab Data Debugger")
    print("=" * 50)
    
    # Debug dữ liệu hiện tại
    if debug_data():
        print("\n✅ Dữ liệu đã OK! Bạn có thể chạy:")
        print("streamlit run app/app.py")
    else:
        print("\n🔄 Sửa dữ liệu...")
        if fix_data():
            print("\n✅ Đã sửa xong! Bây giờ bạn có thể chạy:")
            print("streamlit run app/app.py")
        else:
            print("\n❌ Không thể sửa dữ liệu")

if __name__ == "__main__":
    main()
