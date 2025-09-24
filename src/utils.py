import pandas as pd
from pathlib import Path

def load_data():
    """Load dữ liệu từ parquet file"""
    DATA_DIR = Path("data/processed")
    file = DATA_DIR/"prices.parquet" if (DATA_DIR/"prices.parquet").exists() else DATA_DIR/"sample.parquet"
    return pd.read_parquet(file)
