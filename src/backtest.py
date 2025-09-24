import pandas as pd
import numpy as np

def add_returns(df: pd.DataFrame) -> pd.DataFrame:
    """Thêm cột returns vào dataframe"""
    df = df.sort_values(["Ticker","Date"]).copy()
    df["ret"] = df.groupby("Ticker")["Close"].pct_change()
    return df

def sma_crossover(df: pd.DataFrame, short=50, long=200) -> pd.DataFrame:
    """Chiến lược SMA Crossover"""
    df = df.copy()
    df[f"sma_{short}"] = df.groupby("Ticker")["Close"].transform(lambda s: s.rolling(short).mean())
    df[f"sma_{long}"]  = df.groupby("Ticker")["Close"].transform(lambda s: s.rolling(long).mean())
    df["pos"] = (df[f"sma_{short}"] > df[f"sma_{long}"]).astype(int)
    df["strat_ret"] = df["pos"].shift(1) * df["ret"]
    df["equity"] = (1 + df["strat_ret"].fillna(0)).groupby(df["Ticker"]).cumprod()
    return df

def mean_reversion(df: pd.DataFrame, lookback=20, z_entry=1.0) -> pd.DataFrame:
    """Chiến lược Mean Reversion"""
    df = df.copy()
    rolling_mean = df.groupby("Ticker")["Close"].transform(lambda s: s.rolling(lookback).mean())
    rolling_std  = df.groupby("Ticker")["Close"].transform(lambda s: s.rolling(lookback).std())
    z = (df["Close"] - rolling_mean) / (rolling_std.replace(0,np.nan))
    df["pos"] = (-z.abs().lt(z_entry)).astype(int) * 0 + np.where(z < -z_entry, 1, np.where(z > z_entry, -1, 0))
    df["strat_ret"] = df["pos"].shift(1) * df["ret"]
    df["equity"] = (1 + df["strat_ret"].fillna(0)).groupby(df["Ticker"]).cumprod()
    return df
