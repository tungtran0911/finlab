#!/usr/bin/env python3
"""
Demo script để test FinLab
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.append('src')

def test_imports():
    """Test import các module"""
    try:
        import pandas as pd
        import numpy as np
        print("✅ pandas, numpy imported successfully")
        
        from src.backtest import sma_crossover, mean_reversion
        from src.metrics import equity_metrics
        print("✅ Backtest modules imported successfully")
        
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_data_ingestion():
    """Test data ingestion"""
    try:
        from src.ingest import fetch_prices
        print("✅ Data ingestion module imported")
        
        # Test với sample data
        import pandas as pd
        dates = pd.date_range("2022-01-01", periods=100, freq="B")
        price = pd.Series(100, index=dates).cumprod()*0+100
        sdf = pd.DataFrame({"Date": dates, "Close": price.values, "Ticker": "DEMO"})
        
        # Save sample data
        DATA_DIR = Path("data/processed")
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        sdf.to_parquet(DATA_DIR/"sample.parquet", index=False)
        print("✅ Sample data created")
        
        return True
    except Exception as e:
        print(f"❌ Data ingestion error: {e}")
        return False

def test_backtest():
    """Test backtest functionality"""
    try:
        from src.backtest import add_returns, sma_crossover
        from src.metrics import equity_metrics
        
        # Load sample data
        import pandas as pd
        df = pd.read_parquet("data/processed/sample.parquet")
        df = add_returns(df)
        
        # Test SMA crossover
        result = sma_crossover(df, short=10, long=20)
        metrics = equity_metrics(result)
        
        print(f"✅ Backtest completed - CAGR: {metrics['CAGR']:.2%}")
        return True
    except Exception as e:
        print(f"❌ Backtest error: {e}")
        return False

def main():
    """Main demo function"""
    print("🚀 FinLab Demo")
    print("=" * 50)
    
    # Test imports
    if not test_imports():
        print("❌ Import test failed")
        return
    
    # Test data ingestion
    if not test_data_ingestion():
        print("❌ Data ingestion test failed")
        return
    
    # Test backtest
    if not test_backtest():
        print("❌ Backtest test failed")
        return
    
    print("=" * 50)
    print("✅ All tests passed! FinLab is ready to use.")
    print("\n📋 Next steps:")
    print("1. Install dependencies: pip install -r requirements.txt")
    print("2. Run Streamlit: streamlit run app/app.py")
    print("3. Build RAG index: python app/rag/build_index.py")

if __name__ == "__main__":
    main()
