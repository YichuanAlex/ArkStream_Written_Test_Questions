import pandas as pd
from pathlib import Path


def load_data(csv_path: str) -> pd.DataFrame:
    p = Path(csv_path)
    df = pd.read_csv(p)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"])
    elif "timestamp" in df.columns:
        df["date"] = pd.to_datetime(df["timestamp"]).dt.date
        df["date"] = pd.to_datetime(df["date"])
    if "trader" in df.columns:
        df["trader"] = df["trader"].astype(str)
    elif "user" in df.columns:
        df["trader"] = df["user"].astype(str)
    if "equity" in df.columns:
        df["equity"] = pd.to_numeric(df["equity"], errors="coerce")
    elif "cross_margin_summary_account_value" in df.columns:
        df["equity"] = pd.to_numeric(df["cross_margin_summary_account_value"], errors="coerce")
    if "pnl" in df.columns:
        df["pnl"] = pd.to_numeric(df["pnl"], errors="coerce")
    else:
        if "net_deposit" in df.columns and "equity" in df.columns:
            df["net_deposit"] = pd.to_numeric(df["net_deposit"], errors="coerce")
            df["pnl"] = df["equity"] - df["net_deposit"]
    df = df.dropna(subset=["trader", "date", "equity", "pnl"])
    df = df.sort_values(["trader", "date"]).reset_index(drop=True)
    return df


def compute_daily_returns(df: pd.DataFrame, min_equity: float = 100.0) -> pd.DataFrame:
    g = []
    for t, d in df.groupby("trader"):
        d = d.sort_values("date").copy()
        d["delta_pnl"] = d["pnl"].diff()
        d["prev_equity"] = d["equity"].shift(1)
        d.loc[d["prev_equity"].abs() <= min_equity, "delta_pnl"] = pd.NA
        d["ret"] = d["delta_pnl"] / d["prev_equity"]
        g.append(d)
    out = pd.concat(g, ignore_index=True)
    out = out.dropna(subset=["ret"])
    return out[["trader", "date", "equity", "pnl", "ret"]]
