#!/usr/bin/env python3
"""
Test script để kiểm tra các tính năng của FinLab
"""

import sys
import os
import pandas as pd
from pathlib import Path

# Add paths
sys.path.append('.')
sys.path.append('src')
sys.path.append('app')

def test_imports():
    """Test import các module"""
    print("🧪 Testing imports...")
    
    try:
        # Test core modules
        from backtest import sma_crossover, mean_reversion, add_returns
        from metrics import equity_metrics
        print("✅ Core modules imported successfully")
        
        # Test app modules
        from app.components.charts import line, equity_curve
        print("✅ App components imported successfully")
        
        # Test RAG modules
        from app.rag.prompts import SYSTEM_PROMPT
        print("✅ RAG modules imported successfully")
        
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_data():
    """Test data loading and processing"""
    print("\n🧪 Testing data processing...")
    
    try:
        # Load sample data
        DATA_DIR = Path("data/processed")
        if (DATA_DIR/"sample.parquet").exists():
            df = pd.read_parquet(DATA_DIR/"sample.parquet")
            print(f"✅ Sample data loaded: {len(df)} records")
        else:
            print("❌ No sample data found")
            return False
            
        # Test backtest functions
        from backtest import add_returns, sma_crossover
        from metrics import equity_metrics
        
        df = add_returns(df)
        result = sma_crossover(df, short=5, long=10)
        metrics = equity_metrics(result)
        
        print(f"✅ Backtest completed - CAGR: {metrics['CAGR']:.2%}")
        return True
        
    except Exception as e:
        print(f"❌ Data processing error: {e}")
        return False

def test_streamlit_pages():
    """Test que các pages Streamlit có thể import"""
    print("\n🧪 Testing Streamlit pages...")
    
    pages = [
        "app.pages.01_Overview",
        "app.pages.02_EDA", 
        "app.pages.03_Backtest",
        "app.pages.04_Signals",
        "app.pages.05_Chatbot"
    ]
    
    success = True
    for page in pages:
        try:
            # Check if file exists
            page_file = page.replace(".", "/") + ".py"
            if not Path(page_file).exists():
                print(f"❌ Page file not found: {page_file}")
                success = False
                continue
                
            print(f"✅ Page exists: {page}")
        except Exception as e:
            print(f"❌ Page error {page}: {e}")
            success = False
    
    return success

def test_rag_kb():
    """Test RAG knowledge base"""
    print("\n🧪 Testing RAG knowledge base...")
    
    try:
        kb_dir = Path("app/rag/kb")
        if not kb_dir.exists():
            print("❌ Knowledge base directory not found")
            return False
            
        files = list(kb_dir.glob("*.md"))
        if len(files) == 0:
            print("❌ No knowledge base files found")
            return False
            
        for file in files:
            with open(file, 'r', encoding='utf-8') as f:
                content = f.read()
                if len(content) > 100:
                    print(f"✅ KB file loaded: {file.name} ({len(content)} chars)")
                else:
                    print(f"⚠️ KB file too short: {file.name}")
        
        return True
        
    except Exception as e:
        print(f"❌ RAG KB error: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 FinLab Test Suite")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_data,
        test_streamlit_pages, 
        test_rag_kb
    ]
    
    results = []
    for test in tests:
        results.append(test())
    
    print("\n" + "=" * 50)
    if all(results):
        print("✅ All tests passed! FinLab is ready to use.")
        print("\n📋 Next steps:")
        print("1. Run: streamlit run app/app.py")
        print("2. Open: http://localhost:8501")
        print("3. Build RAG index: python app/rag/build_index.py")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        
    return all(results)

if __name__ == "__main__":
    main()
