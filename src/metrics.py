import numpy as np
import pandas as pd
from scipy.stats import skew, kurtosis


def max_drawdown(series: pd.Series) -> float:
    cum = (1 + series.fillna(0)).cumprod()
    peak = cum.cummax()
    dd = (cum - peak) / peak
    return -dd.min() if len(dd) else 0.0


def annualize_mean(std_periods: int, mean_ret: float) -> float:
    return mean_ret * std_periods


def annualize_vol(std_periods: int, vol: float) -> float:
    return vol * np.sqrt(std_periods)


def compute_trader_metrics(returns_df: pd.DataFrame, periods_per_year: int = 365) -> pd.DataFrame:
    def one(d: pd.DataFrame) -> dict:
        r = d["ret"].dropna()
        n = r.shape[0]
        mu_d = r.mean()
        vol_d = r.std(ddof=1)
        skew_r = skew(r) if n > 2 else 0.0
        kurt_r = kurtosis(r, fisher=True) if n > 3 else 0.0
        mdd = max_drawdown(r)
        mu_a = annualize_mean(periods_per_year, mu_d)
        vol_a = annualize_vol(periods_per_year, vol_d) if vol_d > 0 else 0.0
        sharpe = mu_a / vol_a if vol_a > 0 else 0.0
        downside = r[r < 0].std(ddof=1)
        sortino = mu_a / (downside * np.sqrt(periods_per_year)) if downside and downside > 0 else 0.0
        calmar = mu_a / mdd if mdd > 0 else 0.0
        hit_rate = (r > 0).mean() if n > 0 else 0.0
        r1 = r.rolling(30).mean()
        stab = r1.std(ddof=1) if r1.shape[0] > 10 else np.nan
        return dict(
            trader=d["trader"].iloc[0],
            days=n,
            mu_d=mu_d,
            vol_d=vol_d,
            mu_a=mu_a,
            vol_a=vol_a,
            sharpe=sharpe,
            sortino=sortino,
            calmar=calmar,
            mdd=mdd,
            hit_rate=hit_rate,
            skew=skew_r,
            kurt=kurt_r,
            stability=stab,
        )

    rows = []
    for t, d in returns_df.groupby("trader"):
        rows.append(one(d))
    met = pd.DataFrame(rows)
    return met


def pairwise_correlation(returns_df: pd.DataFrame, traders: list) -> pd.DataFrame:
    pivot = returns_df[returns_df["trader"].isin(traders)].pivot(index="date", columns="trader", values="ret")
    corr = pivot.corr(min_periods=20)
    return corr
