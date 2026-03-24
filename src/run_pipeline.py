import os
from pathlib import Path
import pandas as pd
from src.data_loader import load_data, compute_daily_returns
from src.metrics import compute_trader_metrics, pairwise_correlation
from src.selection import universe_filter, tiering, deduplicate_by_correlation
from src.allocation import allocate, layered_allocate
from src.backtest import simulate_portfolio, summary_stats
from src.plots import plot_metrics_scatter, plot_correlation_heatmap, plot_portfolio_equity
from src.preprocess import winsorize_returns


def main():
    base = Path(__file__).resolve().parents[1]
    csv_path = os.environ.get("ARKSTREAM_CSV", str(base / "笔试题数据包.csv"))
    out_dir = base / "output"
    fig_dir = out_dir / "figures"
    tbl_dir = out_dir / "tables"
    out_dir.mkdir(exist_ok=True)
    fig_dir.mkdir(parents=True, exist_ok=True)
    tbl_dir.mkdir(parents=True, exist_ok=True)

    raw = load_data(csv_path)
    rets_raw = compute_daily_returns(raw, min_equity=200.0)
    rets = winsorize_returns(rets_raw, 0.02, 0.98)
    met = compute_trader_metrics(rets)
    met = tiering(met)
    uni = universe_filter(met, min_days=100, min_sharpe=0.6, max_mdd=0.45)
    top = uni.head(200)
    corr = pairwise_correlation(rets, top["trader"].tolist()).fillna(0)
    dedup = deduplicate_by_correlation(corr, max_corr=0.85)
    selected = top[top["trader"].isin(dedup)].copy()
    selected = selected.head(30)
    weights = layered_allocate(rets, selected)

    port = simulate_portfolio(rets[rets["trader"].isin(weights.index)], weights, lag_days=1, daily_cost_bps=1.5)
    stats = summary_stats(port)

    plot_metrics_scatter(selected, str(fig_dir))
    plot_correlation_heatmap(pairwise_correlation(rets, selected["trader"].tolist()), str(fig_dir))
    plot_portfolio_equity(port, str(fig_dir))

    selected.to_csv(tbl_dir / "selected_traders.csv", index=False)
    weights.rename("weight").to_frame().to_csv(tbl_dir / "weights.csv")
    port.to_csv(tbl_dir / "portfolio_timeseries.csv")
    pd.DataFrame([stats]).to_csv(tbl_dir / "portfolio_stats.csv", index=False)

    print("Selected:", len(selected))
    print("Stats:", stats)
    print("Output:", out_dir)


if __name__ == "__main__":
    main()
