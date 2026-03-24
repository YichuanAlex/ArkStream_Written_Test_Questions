import os
from pathlib import Path
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


def ensure_dir(path: str):
    Path(path).mkdir(parents=True, exist_ok=True)


def plot_metrics_scatter(metrics: pd.DataFrame, outdir: str):
    ensure_dir(outdir)
    plt.figure(figsize=(8, 6))
    sns.scatterplot(data=metrics, x="vol_a", y="mu_a", hue="tier", alpha=0.7, s=40)
    plt.xlabel("Ann Vol")
    plt.ylabel("Ann Return")
    plt.title("Managers: Return vs Volatility")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(outdir, "return_vs_vol.png"))
    plt.close()


def plot_correlation_heatmap(corr: pd.DataFrame, outdir: str):
    ensure_dir(outdir)
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, cmap="coolwarm", center=0, square=True, cbar=True)
    plt.title("Traders Correlation")
    plt.tight_layout()
    plt.savefig(os.path.join(outdir, "correlation_heatmap.png"))
    plt.close()


def plot_portfolio_equity(port: pd.DataFrame, outdir: str):
    ensure_dir(outdir)
    fig, ax = plt.subplots(2, 1, figsize=(10, 8), sharex=True, gridspec_kw={"height_ratios": [3, 1]})
    port["equity"].plot(ax=ax[0])
    ax[0].set_ylabel("Equity")
    ax[0].set_title("Portfolio Equity")
    port["drawdown"].plot(ax=ax[1], color="red")
    ax[1].set_ylabel("Drawdown")
    plt.tight_layout()
    plt.savefig(os.path.join(outdir, "portfolio_equity.png"))
    plt.close()
