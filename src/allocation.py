import numpy as np
import pandas as pd


def vol_target_weights(returns_df: pd.DataFrame, traders: list, min_weight: float = 0.0, max_weight: float = 0.15) -> pd.Series:
    pivot = returns_df[returns_df["trader"].isin(traders)].pivot(index="date", columns="trader", values="ret")
    vols = pivot.std(ddof=1)
    inv = 1.0 / vols.replace(0, np.nan)
    w = inv / inv.sum()
    w = w.fillna(0.0)
    w = w.clip(lower=min_weight)
    if w.sum() > 0:
        w = w / w.sum()
    w = w.clip(upper=max_weight)
    if w.sum() > 0:
        w = w / w.sum()
    return w


def hrp_weights(cov: pd.DataFrame) -> pd.Series:
    corr = cov.copy()
    dist = ((1 - corr).clip(lower=0) ** 0.5).values
    from scipy.cluster.hierarchy import linkage, dendrogram
    from scipy.spatial.distance import squareform
    Z = linkage(squareform(dist, checks=False), "ward")
    order = dendrogram(Z, no_plot=True)["leaves"]
    cols = corr.columns[order]
    w = pd.Series(1.0, index=cols)
    def cluster_var(c):
        sub = corr.loc[c, c]
        ivp = 1 / np.diag(sub)
        ivp = ivp / ivp.sum()
        return ivp @ sub.values @ ivp
    clusters = [list(cols)]
    while len(clusters) > 0:
        clusters = sorted(clusters, key=len, reverse=True)
        c = clusters.pop(0)
        if len(c) <= 1:
            continue
        k = len(c) // 2
        c1 = c[:k]
        c2 = c[k:]
        v1 = cluster_var(c1)
        v2 = cluster_var(c2)
        alpha = 1 - v1 / (v1 + v2)
        w[c1] *= alpha
        w[c2] *= 1 - alpha
        if len(c1) > 1:
            clusters.append(c1)
        if len(c2) > 1:
            clusters.append(c2)
    w = w / w.sum()
    return w


def allocate(returns_df: pd.DataFrame, traders: list, method: str = "vol_rp", max_weight: float = 0.2) -> pd.Series:
    pivot = returns_df[returns_df["trader"].isin(traders)].pivot(index="date", columns="trader", values="ret")
    cov = pivot.corr().fillna(0)
    if method == "hrp":
        w = hrp_weights(cov)
    else:
        w = vol_target_weights(returns_df, traders)
    w = w.reindex(traders).fillna(0.0)
    w = w.clip(upper=max_weight)
    if w.sum() > 0:
        w = w / w.sum()
    return w


def layered_allocate(returns_df: pd.DataFrame, selected_df: pd.DataFrame, budgets: dict = None) -> pd.Series:
    if budgets is None:
        budgets = {"A": 0.6, "B": 0.3, "C": 0.1}
    tiers = selected_df.set_index("trader")["tier"].to_dict()
    res = pd.Series(dtype=float)
    for tier, budget in budgets.items():
        subs = [t for t in tiers if tiers[t] == tier]
        if not subs:
            continue
        w_sub = vol_target_weights(returns_df, subs, max_weight=0.15 if tier == "A" else 0.1 if tier == "B" else 0.07)
        w_sub = w_sub * budget
        res = res.add(w_sub, fill_value=0.0)
    if res.sum() > 0:
        res = res / res.sum()
    return res
