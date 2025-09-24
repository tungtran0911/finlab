import numpy as np
import pandas as pd

def equity_metrics(df: pd.DataFrame, equity_col="equity", ret_col="strat_ret"):
    """Tính toán các metrics cơ bản cho equity curve"""
    g = df.dropna(subset=[equity_col, ret_col])
    if g.empty:
        return {"CAGR": None, "Sharpe": None, "MaxDD": None}
    n = len(g)
    cagr = (g[equity_col].iloc[-1])**(252/max(n,1)) - 1
    sharpe = np.sqrt(252) * g[ret_col].mean() / g[ret_col].std() if g[ret_col].std() else None
    dd = (g[equity_col] / g[equity_col].cummax() - 1).min()
    return {"CAGR": float(cagr), "Sharpe": (float(sharpe) if sharpe is not None else None), "MaxDD": float(dd)}
