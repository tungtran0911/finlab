#!/usr/bin/env python3
"""
Test script để tải dữ liệu S&P 500
"""

import sys
sys.path.append('src')

from ingest import fetch_prices, TICKERS
import pandas as pd

def test_sp500_data():
    """Test tải dữ liệu S&P 500"""
    print("🚀 Test tải dữ liệu S&P 500")
    print("=" * 50)
    
    # Test với một vài tickers trước
    test_tickers = ["^GSPC", "AAPL", "MSFT", "TSLA"]
    print(f"Test với {len(test_tickers)} tickers: {test_tickers}")
    
    df = fetch_prices(test_tickers, period="1y")
    
    if not df.empty:
        print(f"\n✅ Thành công! Tải được {len(df)} records")
        print(f"📊 Thống kê:")
        print(f"- Số tickers: {df['Ticker'].nunique()}")
        print(f"- Số ngày: {df['Date'].nunique()}")
        print(f"- Từ: {df['Date'].min()} đến {df['Date'].max()}")
        
        print(f"\n📈 Dữ liệu mẫu:")
        print(df.head(10))
        
        # Test với tất cả tickers
        print(f"\n🔄 Bây giờ tải tất cả {len(TICKERS)} tickers...")
        full_df = fetch_prices(TICKERS, period="2y")
        
        if not full_df.empty:
            print(f"✅ Tải thành công {len(full_df)} records cho {full_df['Ticker'].nunique()} tickers")
            return True
        else:
            print("❌ Không tải được dữ liệu đầy đủ")
            return False
    else:
        print("❌ Không tải được dữ liệu")
        return False

if __name__ == "__main__":
    success = test_sp500_data()
    if success:
        print("\n🎉 Test thành công! Bạn có thể chạy:")
        print("python -m src.ingest")
        print("streamlit run app/app.py")
    else:
        print("\n❌ Test thất bại. Kiểm tra kết nối internet và thử lại.")
