import pandas as pd
import numpy as np


def winsorize_returns(returns_df: pd.DataFrame, lower_q: float = 0.01, upper_q: float = 0.99) -> pd.DataFrame:
    xs = []
    for t, d in returns_df.groupby("trader"):
        lo = d["ret"].quantile(lower_q)
        hi = d["ret"].quantile(upper_q)
        z = d.copy()
        z["ret"] = z["ret"].clip(lower=lo, upper=hi)
        xs.append(z)
    return pd.concat(xs, ignore_index=True)


def standardize_returns(returns_df: pd.DataFrame, window: int = 90) -> pd.DataFrame:
    xs = []
    for t, d in returns_df.groupby("trader"):
        d = d.sort_values("date").copy()
        r = d["ret"]
        mu = r.rolling(window).median()
        vol = r.rolling(window).std(ddof=1)
        z = (r - mu) / vol.replace(0, np.nan)
        d["ret"] = z.replace([np.inf, -np.inf], np.nan)
        xs.append(d.dropna(subset=["ret"]))
    if xs:
        return pd.concat(xs, ignore_index=True)
    return returns_df
