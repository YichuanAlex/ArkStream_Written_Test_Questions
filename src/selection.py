import pandas as pd
import numpy as np


def universe_filter(metrics: pd.DataFrame, min_days: int = 90, min_sharpe: float = 0.5, max_mdd: float = 0.5) -> pd.DataFrame:
    m = metrics.dropna(subset=["days", "sharpe", "mdd"]).copy()
    m = m[(m["days"] >= min_days)]
    m = m[(m["mdd"] <= max_mdd)]
    m = m[(m["sharpe"] >= min_sharpe)]
    return m.sort_values(["sharpe", "calmar", "vol_a"], ascending=[False, False, True])


def tiering(metrics: pd.DataFrame) -> pd.DataFrame:
    x = metrics.copy()
    cond_a = (x["days"] >= 120) & (x["sharpe"] >= 0.8) & (x["mdd"] <= 0.35) & (x["calmar"] >= 1.0)
    cond_b = (x["days"] >= 90) & (x["sharpe"] >= 0.5) & (x["mdd"] <= 0.5)
    x["tier"] = np.where(cond_a, "A", np.where(cond_b, "B", "C"))
    return x


def deduplicate_by_correlation(corr: pd.DataFrame, max_corr: float = 0.85) -> list:
    remaining = set(corr.columns.tolist())
    selected = []
    while remaining:
        best = None
        best_score = -1e9
        for t in list(remaining):
            c = corr.loc[t, list(remaining)].drop(index=t)
            avg_corr = c.mean() if not c.empty else 0.0
            score = -avg_corr
            if score > best_score:
                best_score = score
                best = t
        selected.append(best)
        to_remove = set([best])
        for other in list(remaining):
            if other == best:
                continue
            if abs(corr.loc[best, other]) >= max_corr:
                to_remove.add(other)
        remaining -= to_remove
    return selected
