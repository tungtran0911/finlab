import yfinance as yf
import pandas as pd
from pathlib import Path

# S&P 500 và các cổ phiếu lớn
TICKERS = [
    "^GSPC",  # S&P 500 Index
    "^DJI",   # Dow Jones
    "^IXIC",  # NASDAQ
    "AAPL",   # Apple
    "MSFT",   # Microsoft
    "GOOGL",  # Google
    "AMZN",   # Amazon
    "TSLA",   # Tesla
    "META",   # Meta
    "NVDA",   # NVIDIA
    "BRK-B",  # Berkshire Hathaway
    "UNH",    # UnitedHealth
    "JNJ",    # Johnson & Johnson
    "JPM",    # JPMorgan Chase
    "V",      # Visa
    "PG",     # Procter & Gamble
    "HD",     # Home Depot
    "MA",     # Mastercard
    "DIS",    # Disney
    "ADBE"    # Adobe
]
DATA_DIR = Path("data/processed")
DATA_DIR.mkdir(parents=True, exist_ok=True)

def fetch_prices(tickers, period="5y"):
    """Tải dữ liệu giá từ yfinance"""
    frames = []
    print(f"Đang tải dữ liệu cho {len(tickers)} tickers...")
    
    for i, t in enumerate(tickers):
        try:
            print(f"[{i+1}/{len(tickers)}] Tải {t}...")
            # Tải từng ticker riêng biệt để tránh MultiIndex
            df = yf.download(t, period=period, auto_adjust=True, progress=False)
            if df.empty: 
                print(f"  ⚠️ Không có dữ liệu cho {t}")
                continue
            
            # Reset index để có cột Date
            df = df.reset_index()
            
            # Thêm cột Ticker và Name
            df["Ticker"] = t
            if t.startswith("^"):
                df["Name"] = {"^GSPC": "S&P 500", "^DJI": "Dow Jones", "^IXIC": "NASDAQ"}.get(t, t)
            else:
                df["Name"] = t
            
            # Chỉ lấy các cột cần thiết
            df = df[["Date", "Open", "High", "Low", "Close", "Volume", "Ticker", "Name"]]
            
            frames.append(df)
            print(f"  ✅ Đã tải {len(df)} records cho {t}")
        except Exception as e:
            print(f"  ❌ Lỗi tải {t}: {e}")
            continue
    
    if frames:
        result = pd.concat(frames, ignore_index=True)
        print(f"✅ Tổng cộng: {len(result)} records cho {result['Ticker'].nunique()} tickers")
        return result
    else:
        print("❌ Không tải được dữ liệu nào")
        return pd.DataFrame()

if __name__ == "__main__":
    try:
        df = fetch_prices(TICKERS)
        if df.empty: 
            raise ValueError("Không tải được dữ liệu")
        
        # Lưu dữ liệu thật
        df.to_parquet(DATA_DIR/"prices.parquet", index=False)
        print(f"✅ Đã lưu {len(df)} records cho {df['Ticker'].nunique()} tickers")
        
        # Hiển thị thống kê
        print("\n📊 Thống kê dữ liệu:")
        print(f"- Số ngày dữ liệu: {df['Date'].nunique()}")
        print(f"- Từ: {df['Date'].min().strftime('%Y-%m-%d')} đến {df['Date'].max().strftime('%Y-%m-%d')}")
        print(f"- Các tickers: {', '.join(df['Ticker'].unique())}")
        
    except Exception as e:
        print(f"❌ Lỗi tải dữ liệu: {e}")
        print("🔄 Tạo sample data...")
        # Fallback: tạo sample giả lập nếu không tải được
        dates = pd.date_range("2022-01-01", periods=400, freq="B")
        price = pd.Series(100, index=dates).cumprod()*0+100
        sdf = pd.DataFrame({
            "Date": dates, 
            "Close": price.values, 
            "Ticker": "DEMO",
            "Name": "Demo Data"
        })
        sdf.to_parquet(DATA_DIR/"sample.parquet", index=False)
        print("✅ Đã tạo sample data")
