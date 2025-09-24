#!/usr/bin/env python3
"""
Script để reset và tải lại dữ liệu
"""

import os
import sys
from pathlib import Path

# Add paths
sys.path.append('src')

def reset_data():
    """Xóa dữ liệu cũ và tải lại"""
    print("🔄 Reset dữ liệu...")
    
    DATA_DIR = Path("data/processed")
    prices_file = DATA_DIR/"prices.parquet"
    sample_file = DATA_DIR/"sample.parquet"
    
    # Xóa file cũ
    if prices_file.exists():
        os.remove(prices_file)
        print(f"✅ Đã xóa {prices_file}")
    
    if sample_file.exists():
        os.remove(sample_file)
        print(f"✅ Đã xóa {sample_file}")
    
    print("🔄 Tải dữ liệu mới...")
    
    try:
        from ingest import fetch_prices, TICKERS
        
        # Tải với ít tickers trước để test
        test_tickers = ["^GSPC", "AAPL", "MSFT", "TSLA"]
        print(f"Test với {len(test_tickers)} tickers...")
        
        df = fetch_prices(test_tickers, period="1y")
        
        if not df.empty:
            # Lưu dữ liệu
            DATA_DIR.mkdir(parents=True, exist_ok=True)
            df.to_parquet(prices_file, index=False)
            print(f"✅ Đã lưu {len(df)} records")
            
            # Kiểm tra cấu trúc
            print(f"📊 Cấu trúc: {df.columns.tolist()}")
            print(f"📈 Sample data:")
            print(df.head())
            
            return True
        else:
            print("❌ Không tải được dữ liệu")
            return False
            
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return False

def main():
    """Main function"""
    print("🔄 FinLab Data Reset")
    print("=" * 50)
    
    success = reset_data()
    
    if success:
        print("\n✅ Reset thành công! Bây giờ bạn có thể chạy:")
        print("streamlit run app/app.py")
    else:
        print("\n❌ Reset thất bại. Kiểm tra kết nối internet.")

if __name__ == "__main__":
    main()
