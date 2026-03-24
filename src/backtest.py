import numpy as np
import pandas as pd


def simulate_portfolio(returns_df: pd.DataFrame, weights: pd.Series, lag_days: int = 1, daily_cost_bps: float = 1.0) -> pd.DataFrame:
    pivot = returns_df.pivot(index="date", columns="trader", values="ret").sort_index()
    pivot = pivot[weights.index]
    shifted = pivot.shift(lag_days)
    port_ret = (shifted * weights.values).sum(axis=1)
    cost = daily_cost_bps / 10000.0
    port_ret = port_ret - cost
    equity = (1 + port_ret.fillna(0)).cumprod()
    dd = equity / equity.cummax() - 1
    out = pd.DataFrame(dict(port_ret=port_ret, equity=equity, drawdown=dd))
    out = out.dropna()
    return out


def summary_stats(port: pd.DataFrame, periods_per_year: int = 365) -> dict:
    r = port["port_ret"].dropna()
    mu = r.mean() * periods_per_year
    vol = r.std(ddof=1) * np.sqrt(periods_per_year)
    sharpe = mu / vol if vol > 0 else 0.0
    mdd = -port["drawdown"].min() if "drawdown" in port.columns else 0.0
    calmar = mu / mdd if mdd > 0 else 0.0
    return dict(ann_return=mu, ann_vol=vol, sharpe=sharpe, max_drawdown=mdd, calmar=calmar)
