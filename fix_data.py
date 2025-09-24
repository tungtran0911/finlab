#!/usr/bin/env python3
"""
Script để kiểm tra và sửa dữ liệu
"""

import pandas as pd
import sys
from pathlib import Path

# Add paths
sys.path.append('src')

def check_data():
    """Kiểm tra dữ liệu hiện tại"""
    print("🔍 Kiểm tra dữ liệu hiện tại...")
    
    DATA_DIR = Path("data/processed")
    prices_file = DATA_DIR/"prices.parquet"
    sample_file = DATA_DIR/"sample.parquet"
    
    if prices_file.exists():
        print(f"✅ Tìm thấy {prices_file}")
        df = pd.read_parquet(prices_file)
        print(f"📊 Cấu trúc dữ liệu: {df.columns.tolist()}")
        print(f"📈 Số records: {len(df)}")
        
        # Kiểm tra MultiIndex
        if isinstance(df.columns, pd.MultiIndex):
            print("❌ Dữ liệu có MultiIndex - cần reset")
            return False
        
        # Kiểm tra cột Date
        if "Date" in df.columns:
            print(f"📅 Date range: {df['Date'].min()} đến {df['Date'].max()}")
        else:
            print("❌ Không có cột 'Date'")
            return False
        
        if "Ticker" in df.columns:
            print(f"✅ Có cột 'Ticker': {df['Ticker'].unique()}")
            return True
        else:
            print("❌ Không có cột 'Ticker'")
            return False
    elif sample_file.exists():
        print(f"⚠️ Chỉ có sample data: {sample_file}")
        df = pd.read_parquet(sample_file)
        print(f"📊 Cấu trúc: {df.columns.tolist()}")
        return False
    else:
        print("❌ Không có dữ liệu nào")
        return False

def download_new_data():
    """Tải dữ liệu mới"""
    print("\n🚀 Tải dữ liệu mới...")
    
    try:
        from ingest import fetch_prices, TICKERS
        df = fetch_prices(TICKERS, period="2y")
        
        if not df.empty:
            DATA_DIR = Path("data/processed")
            DATA_DIR.mkdir(parents=True, exist_ok=True)
            df.to_parquet(DATA_DIR/"prices.parquet", index=False)
            print(f"✅ Đã lưu {len(df)} records")
            return True
        else:
            print("❌ Không tải được dữ liệu")
            return False
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return False

def main():
    """Main function"""
    print("🔧 FinLab Data Fixer")
    print("=" * 50)
    
    # Kiểm tra dữ liệu hiện tại
    has_good_data = check_data()
    
    if not has_good_data:
        print("\n🔄 Tải dữ liệu mới...")
        success = download_new_data()
        
        if success:
            print("\n✅ Hoàn thành! Bây giờ bạn có thể chạy:")
            print("streamlit run app/app.py")
        else:
            print("\n❌ Không thể tải dữ liệu. Kiểm tra kết nối internet.")
    else:
        print("\n✅ Dữ liệu đã OK! Bạn có thể chạy:")
        print("streamlit run app/app.py")

if __name__ == "__main__":
    main()
