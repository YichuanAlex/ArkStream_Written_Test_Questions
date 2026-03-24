# ArkStream Written Test Questions - Quantitative Researcher
# ArkStream 笔试题 - 量化研究员

<div align="center">

**Written Test Project | 笔试项目**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Quantitative Finance](https://img.shields.io/badge/Field-Quantitative%20Finance-green.svg)]()

**Author | 作者**: YichuanAlex (Zixi Jiang)  
**Email | 邮箱**: jiangzixi1527435659@gmail.com  
**Last Updated | 最后更新**: 2026-03-24

</div>

---

## Table of Contents | 目录

- [Overview | 项目概述](#overview--项目概述)
- [Project Background | 项目背景](#project-background--项目背景)
- [Research Objectives | 研究目标](#research-objectives--研究目标)
- [Methodology | 方法论](#methodology--方法论)
- [System Architecture | 系统架构](#system-architecture--系统架构)
- [Key Features | 核心功能](#key-features--核心功能)
- [Project Structure | 项目结构](#project-structure--项目结构)
- [Installation and Setup | 安装与配置](#installation-and-setup--安装与配置)
- [Usage Guide | 使用指南](#usage-guide--使用指南)
- [Output and Results | 输出与结果](#output-and-results--输出与结果)
- [Technical Details | 技术细节](#technical-details--技术细节)
- [Citation | 引用建议](#citation--引用建议)
- [License | 许可证](#license--许可证)
- [Contact | 联系方式](#contact--联系方式)

---

## Overview | 项目概述

**English:**  
This project presents a comprehensive quantitative trading strategy backtesting system developed for the ArkStream quantitative researcher written test. The system implements a multi-trader portfolio gray-scale approach, focusing on trader selection, risk management, and capital allocation strategies based on Hyperliquid perpetual contract account equity sequences.

**中文:**  
本项目是为 ArkStream 量化研究员笔试开发的综合量化交易策略回测系统。系统实现了多交易员跟随组合灰度方案，基于 Hyperliquid 永续合约账户权益序列，专注于交易员筛选、风险管理和资金分配策略。

---

## Project Background | 项目背景

**English:**  
In the cryptocurrency derivatives market, copy trading and following successful traders has become a popular investment strategy. However, selecting the right traders to follow, managing portfolio risk, and allocating capital efficiently remain significant challenges. This project addresses these challenges through:

1. **Data-Driven Selection**: Using quantitative metrics to identify stable and profitable traders
2. **Risk Management**: Implementing multi-layer risk controls at both portfolio and individual trader levels
3. **Optimal Allocation**: Applying volatility-based and hierarchical allocation strategies
4. **Backtesting Framework**: Simulating real-world execution with delays and transaction costs

**中文:**  
在加密货币衍生品市场中，跟单和跟随成功交易员已成为流行的投资策略。然而，选择合适的交易员跟随、管理组合风险和有效分配资金仍是重大挑战。本项目通过以下方式解决这些挑战:

1. **数据驱动筛选**: 使用量化指标识别稳定盈利的交易员
2. **风险管理**: 在组合层和个体交易员层实施多层风险控制
3. **优化配置**: 应用基于波动率和分层的资金分配策略
4. **回测框架**: 模拟真实世界执行延迟和交易成本

---

## Research Objectives | 研究目标

**English:**
1. Develop a robust trader selection framework based on quantitative metrics
2. Implement a hierarchical portfolio management system (A/B/C tiers)
3. Design optimal capital allocation strategies considering risk and correlation
4. Build a comprehensive backtesting framework with realistic execution assumptions
5. Evaluate portfolio performance using multiple risk-adjusted return metrics

**中文:**
1. 开发基于量化指标的稳健交易员筛选框架
2. 实现分层组合管理系统 (A/B/C 层)
3. 设计考虑风险和关联性的最优资金分配策略
4. 构建具有现实执行假设的综合回测框架
5. 使用多重风险调整收益指标评估组合表现

---

## Methodology | 方法论

### 1. Data Processing and Return Calculation | 数据处理与收益计算

**English:**
- **Data Source**: Hyperliquid perpetual contract account daily equity sequences
- **Return Construction**: Time-Weighted Return (TWR) with daily calculation
  - Formula: `r_t = ΔPnL_t / E_{t-1}` (where `E_{t-1} > 0`)
  - Low equity filter: Exclude samples with `E_{t-1} < 200` to avoid distorted returns
- **Robustness Processing**: 
  - Winsorization at 2%/98% percentiles to suppress extreme outliers
  - Minimum sample requirement: `days ≥ 100`

**中文:**
- **数据来源**: Hyperliquid 永续合约账户日级权益序列
- **收益构建**: 时间加权收益 (TWR),按日计算
  - 公式：`r_t = ΔPnL_t / E_{t-1}` (其中 `E_{t-1} > 0`)
  - 低权益过滤：排除 `E_{t-1} < 200` 的样本以避免收益畸高
- **稳健化处理**: 
  - 按 2%/98% 分位数进行 Winsor 化抑制极端异常值
  - 最低样本要求：`days ≥ 100`

### 2. Performance Metrics | 评价指标

**English:**
- **Annualized Return**: `μ_a = μ_d × 365`
- **Annualized Volatility**: `σ_a = σ_d × √365`
- **Sharpe Ratio**: `S = μ_a / σ_a`
- **Sortino Ratio**: `So = μ_a / (σ_- × √365)` (where `σ_-` is downside deviation)
- **Maximum Drawdown**: `MDD = max_t(1 - C_t / max_{s≤t} C_s)`
- **Calmar Ratio**: `Ca = μ_a / MDD`
- **Additional Metrics**: Hit rate, skewness, kurtosis, stability (std of 30-day rolling mean)

**中文:**
- **年化收益**: `μ_a = μ_d × 365`
- **年化波动**: `σ_a = σ_d × √365`
- **夏普比率**: `S = μ_a / σ_a`
- **索提诺比率**: `So = μ_a / (σ_- × √365)` (其中 `σ_-` 为下行偏差)
- **最大回撤**: `MDD = max_t(1 - C_t / max_{s≤t} C_s)`
- **卡玛比率**: `Ca = μ_a / MDD`
- **其他指标**: 命中率、偏度、峰度、稳定性 (30 日均值的标准差)

### 3. Trader Selection Criteria | 交易员筛选标准

**English:**
- **Sample Period**: `days ≥ 100`
- **Risk-Adjusted Returns**: `Sharpe ≥ 0.6`, `MDD ≤ 45%`
- **Stability**: Low standard deviation of 30-day rolling mean
- **Behavioral Characteristics**: Moderate skewness and kurtosis, avoiding "tail lottery" patterns
- **Execution Feasibility**: Reasonable trading frequency and equity scale

**中文:**
- **样本期**: `days ≥ 100`
- **风险调整收益**: `Sharpe ≥ 0.6`, `MDD ≤ 45%`
- **稳定性**: 30 日滚动均值的标准差较低
- **行为特征**: 偏度和峰度不过度极端，避免"尾部彩票型"曲线
- **可执行性**: 合理的交易频率和权益规模

### 4. Hierarchical Management (A/B/C Tiers) | 分层管理 (A/B/C 层)

**English:**
- **Tier A (Core Stable)**: 
  - Requirements: `days ≥ 120`, `Sharpe ≥ 0.8`, `MDD ≤ 35%`, `Calmar ≥ 1.0`
  - Role: Core stable factor, providing baseline returns
  - Budget: 60% of total capital

- **Tier B (Enhancement)**: 
  - Requirements: `days ≥ 90`, `Sharpe ≥ 0.5`, `MDD ≤ 50%`
  - Role: Enhancement layer, contributing excess returns
  - Budget: 30% of total capital

- **Tier C (Exploratory)**: 
  - Requirements: Basic thresholds met but higher volatility or shorter sample
  - Role: Exploratory layer, small weight inclusion with rolling evaluation
  - Budget: 10% of total capital

**中文:**
- **A 层 (核心稳定)**: 
  - 要求：`days ≥ 120`, `Sharpe ≥ 0.8`, `MDD ≤ 35%`, `Calmar ≥ 1.0`
  - 角色：核心稳定因子，承担底盘收益
  - 预算：总资金的 60%

- **B 层 (增强)**: 
  - 要求：`days ≥ 90`, `Sharpe ≥ 0.5`, `MDD ≤ 50%`
  - 角色：增强层，贡献超额回报
  - 预算：总资金的 30%

- **C 层 (试探)**: 
  - 要求：满足基本门槛但波动较大或样本偏短
  - 角色：试探层，小权重纳入，滚动考核
  - 预算：总资金的 10%

### 5. Capital Allocation Strategy | 资金分配策略

**English:**
- **Hierarchical Budget**: A/B/C tiers allocated 60%/30%/10% respectively
- **Intra-Tier Allocation**: Volatility-based risk parity
  - Formula: `w_i ∝ 1/σ_i`
  - Weight caps: A/B/C tiers limited to 15%/10%/7% per trader
- **Correlation Control**: 
  - Deduplication with correlation threshold (0.85)
  - Optional Hierarchical Risk Parity (HRP) for further diversification
- **Rebalancing**: Monthly/quarterly triggers; event-driven rebalancing for abnormal volatility

**中文:**
- **分层预算**: A/B/C 层分别分配 60%/30%/10%
- **组内分配**: 基于波动率的风险平价
  - 公式：`w_i ∝ 1/σ_i`
  - 权重上限：A/B/C 层单个交易员限制为 15%/10%/7%
- **相关性控制**: 
  - 使用相关性阈值 (0.85) 去重
  - 可选层次风险平价 (HRP) 进一步分散
- **再平衡**: 月度/季度触发；异常波动时事件驱动再平衡

---

## System Architecture | 系统架构

```
┌─────────────────────────────────────────────────────────────┐
│                     Data Input Layer                        │
│                  数据输入层                                 │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Hyperliquid Account Equity Data                    │    │
│  │  Hyperliquid 账户权益数据                           │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                  Preprocessing Layer                        │
│                   预处理层                                  │
│  • Daily Return Calculation    日收益计算                   │
│  • Winsorization               缩尾处理                     │
│  • Low Equity Filter           低权益过滤                   │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                   Metrics Calculation                       │
│                    指标计算层                               │
│  • Sharpe, Sortino, Calmar     夏普/索提诺/卡玛比率         │
│  • Max Drawdown                最大回撤                     │
│  • Stability Metrics           稳定性指标                   │
│  • Correlation Matrix          相关性矩阵                   │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                   Selection & Tiering                       │
│                    筛选与分层                               │
│  • Universe Filter             全宇宙筛选                   │
│  • A/B/C Tier Classification   A/B/C 层分类                 │
│  • Correlation Deduplication   相关性去重                   │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                  Capital Allocation                         │
│                    资金分配层                               │
│  • Volatility Target Weighting 波动率目标加权               │
│  • Hierarchical Allocation      分层分配                    │
│  • HRP (Optional)              层次风险平价 (可选)          │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                    Backtesting                              │
│                     回测层                                  │
│  • Portfolio Simulation         组合模拟                    │
│  • Execution Lag (1 day)        执行延迟 (1 天)             │
│  • Transaction Costs (1.5bps)   交易成本 (1.5bps)           │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                 Output & Visualization                      │
│                   输出与可视化                              │
│  • Performance Metrics          表现指标                    │
│  • Equity Curves                权益曲线                    │
│  • Correlation Heatmaps         相关性热力图                │
│  • Summary Tables               汇总表格                    │
└─────────────────────────────────────────────────────────────┘
```

---

## Key Features | 核心功能

**English:**
1. **Comprehensive Metrics System**: 10+ quantitative metrics for trader evaluation
2. **Multi-Layer Risk Management**: Portfolio-level and trader-level dual threshold controls
3. **Hierarchical Allocation**: A/B/C tier system with differentiated strategies
4. **Correlation Control**: Automatic deduplication to avoid concentrated risk
5. **Realistic Backtesting**: Execution lag, transaction costs, and capacity constraints
6. **Automated Pipeline**: End-to-end processing from raw data to final results
7. **Rich Visualization**: Scatter plots, heatmaps, and equity curves

**中文:**
1. **综合指标体系**: 10+ 量化指标用于交易员评估
2. **多层风险管理**: 组合层和交易员层双阈值控制
3. **分层配置**: A/B/C 层系统，差异化策略
4. **相关性控制**: 自动去重避免风险集中
5. **真实回测**: 执行延迟、交易成本和容量约束
6. **自动化流程**: 从原始数据到最终结果的端到端处理
7. **丰富可视化**: 散点图、热力图和权益曲线

---

## Project Structure | 项目结构

```
ArkStream Written Test Questions/
│
├── README.md                              # Project documentation | 项目文档
├── requirements.txt                       # Python dependencies | Python 依赖
├── 笔试题数据包.csv                       # Test dataset | 笔试数据集
├── 实验报告手册.md                        # Experiment report manual | 实验报告手册
├── 笔试题 - ArkStream 量化研究员.pdf       # Written test questions | 笔试题
│
├── src/                                   # Source code | 源代码
│   ├── run_pipeline.py                    # Main execution pipeline | 主执行流程
│   ├── data_loader.py                     # Data loading and return calculation | 数据加载与收益计算
│   ├── preprocess.py                      # Data preprocessing (winsorization) | 数据预处理 (缩尾)
│   ├── metrics.py                         # Performance metrics calculation | 表现指标计算
│   ├── selection.py                       # Trader selection and tiering | 交易员筛选与分层
│   ├── allocation.py                      # Capital allocation strategies | 资金分配策略
│   ├── backtest.py                        # Portfolio backtesting | 组合回测
│   └── plots.py                           # Visualization functions | 可视化函数
│
├── output/                                # Output directory | 输出目录
│   ├── figures/                           # Generated plots | 生成的图表
│   │   ├── correlation_heatmap.png        # Correlation heatmap | 相关性热力图
│   │   ├── portfolio_equity.png           # Portfolio equity curve | 组合权益曲线
│   │   └── return_vs_vol.png              # Return vs volatility scatter | 收益 vs 波动散点图
│   │
│   └── tables/                            # Generated tables | 生成的表格
│       ├── selected_traders.csv           # Selected trader list | 入选交易员列表
│       ├── weights.csv                    # Capital allocation weights | 资金分配权重
│       ├── portfolio_timeseries.csv       # Portfolio timeseries | 组合时间序列
│       └── portfolio_stats.csv            # Portfolio summary statistics | 组合汇总统计
│
└── .vscode/                               # VS Code configuration | VS Code 配置
    └── commands/                          # Command settings | 命令设置
```

---

## Installation and Setup | 安装与配置

### Prerequisites | 前置条件

**English:**
- Python 3.8 or higher
- pip package manager
- Git (for cloning the repository)

**中文:**
- Python 3.8 或更高版本
- pip 包管理器
- Git (用于克隆仓库)

### Installation Steps | 安装步骤

**English:**
```bash
# 1. Clone the repository
git clone https://github.com/YichuanAlex/ArkStream_Written_Test_Questions.git

# 2. Navigate to project directory
cd "ArkStream Written Test Questions"

# 3. Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt
```

**中文:**
```bash
# 1. 克隆仓库
git clone https://github.com/YichuanAlex/ArkStream_Written_Test_Questions.git

# 2. 进入项目目录
cd "ArkStream Written Test Questions"

# 3. 创建虚拟环境 (推荐)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 4. 安装依赖
pip install -r requirements.txt
```

### Dependencies | 依赖包

```txt
numpy==1.26.4          # Numerical computing | 数值计算
pandas==2.2.2          # Data manipulation | 数据处理
scipy==1.11.4          # Scientific computing | 科学计算
scikit-learn==1.3.2    # Machine learning utilities | 机器学习工具
matplotlib==3.8.0      # Plotting library | 绘图库
seaborn==0.13.2        # Statistical visualization | 统计可视化
```

---

## Usage Guide | 使用指南

### Quick Start | 快速开始

**English:**
```bash
# Set environment variable for CSV path (optional)
export ARKSTREAM_CSV="/path/to/笔试题数据包.csv"

# Run the complete pipeline
python src/run_pipeline.py
```

**中文:**
```bash
# 设置 CSV 路径环境变量 (可选)
export ARKSTREAM_CSV="/path/to/笔试题数据包.csv"

# 运行完整流程
python src/run_pipeline.py
```

### Step-by-Step Execution | 分步执行

**English:**
```python
# 1. Load and preprocess data
from src.data_loader import load_data, compute_daily_returns
from src.preprocess import winsorize_returns

raw = load_data("笔试题数据包.csv")
rets_raw = compute_daily_returns(raw, min_equity=200.0)
rets = winsorize_returns(rets_raw, 0.02, 0.98)

# 2. Calculate metrics
from src.metrics import compute_trader_metrics
met = compute_trader_metrics(rets)

# 3. Selection and tiering
from src.selection import universe_filter, tiering
met = tiering(met)
uni = universe_filter(met, min_days=100, min_sharpe=0.6, max_mdd=0.45)

# 4. Correlation deduplication
from src.metrics import pairwise_correlation
from src.selection import deduplicate_by_correlation

top = uni.head(200)
corr = pairwise_correlation(rets, top["trader"].tolist()).fillna(0)
dedup = deduplicate_by_correlation(corr, max_corr=0.85)

# 5. Capital allocation
from src.allocation import layered_allocate
selected = top[top["trader"].isin(dedup)].copy()
weights = layered_allocate(rets, selected)

# 6. Backtest
from src.backtest import simulate_portfolio, summary_stats
port = simulate_portfolio(rets[rets["trader"].isin(weights.index)], 
                          weights, lag_days=1, daily_cost_bps=1.5)
stats = summary_stats(port)

# 7. Visualization
from src.plots import plot_metrics_scatter, plot_correlation_heatmap, plot_portfolio_equity
plot_metrics_scatter(selected, "output/figures")
plot_correlation_heatmap(corr, "output/figures")
plot_portfolio_equity(port, "output/figures")
```

**中文:**
```python
# 1. 加载和预处理数据
from src.data_loader import load_data, compute_daily_returns
from src.preprocess import winsorize_returns

raw = load_data("笔试题数据包.csv")
rets_raw = compute_daily_returns(raw, min_equity=200.0)
rets = winsorize_returns(rets_raw, 0.02, 0.98)

# 2. 计算指标
from src.metrics import compute_trader_metrics
met = compute_trader_metrics(rets)

# 3. 筛选与分层
from src.selection import universe_filter, tiering
met = tiering(met)
uni = universe_filter(met, min_days=100, min_sharpe=0.6, max_mdd=0.45)

# 4. 相关性去重
from src.metrics import pairwise_correlation
from src.selection import deduplicate_by_correlation

top = uni.head(200)
corr = pairwise_correlation(rets, top["trader"].tolist()).fillna(0)
dedup = deduplicate_by_correlation(corr, max_corr=0.85)

# 5. 资金分配
from src.allocation import layered_allocate
selected = top[top["trader"].isin(dedup)].copy()
weights = layered_allocate(rets, selected)

# 6. 回测
from src.backtest import simulate_portfolio, summary_stats
port = simulate_portfolio(rets[rets["trader"].isin(weights.index)], 
                          weights, lag_days=1, daily_cost_bps=1.5)
stats = summary_stats(port)

# 7. 可视化
from src.plots import plot_metrics_scatter, plot_correlation_heatmap, plot_portfolio_equity
plot_metrics_scatter(selected, "output/figures")
plot_correlation_heatmap(corr, "output/figures")
plot_portfolio_equity(port, "output/figures")
```

---

## Output and Results | 输出与结果

### Generated Files | 生成文件

**English:**

1. **Figures** (`output/figures/`):
   - `correlation_heatmap.png`: Trader return correlation heatmap
   - `portfolio_equity.png`: Portfolio cumulative equity curve
   - `return_vs_vol.png`: Risk-return scatter plot

2. **Tables** (`output/tables/`):
   - `selected_traders.csv`: Selected trader list with metrics
   - `weights.csv`: Capital allocation weights per trader
   - `portfolio_timeseries.csv`: Daily portfolio returns and equity
   - `portfolio_stats.csv`: Summary performance statistics

**中文:**

1. **图表** (`output/figures/`):
   - `correlation_heatmap.png`: 交易员收益相关性热力图
   - `portfolio_equity.png`: 组合累计权益曲线
   - `return_vs_vol.png`: 风险收益散点图

2. **表格** (`output/tables/`):
   - `selected_traders.csv`: 入选交易员列表及指标
   - `weights.csv`: 每个交易员的资金分配权重
   - `portfolio_timeseries.csv`: 组合日收益和权益序列
   - `portfolio_stats.csv`: 汇总表现统计

### Example Output | 输出示例

**English:**
```
Selected: 30 traders
Stats: {
    'ann_return': 0.1523,      # 15.23% annualized return
    'ann_vol': 0.0845,         # 8.45% annualized volatility
    'sharpe': 1.80,            # Sharpe ratio
    'max_drawdown': 0.1234,    # 12.34% maximum drawdown
    'calmar': 1.23             # Calmar ratio
}
Output: /path/to/ArkStream Written Test Questions/output
```

**中文:**
```
入选：30 位交易员
统计：{
    'ann_return': 0.1523,      # 15.23% 年化收益
    'ann_vol': 0.0845,         # 8.45% 年化波动
    'sharpe': 1.80,            # 夏普比率
    'max_drawdown': 0.1234,    # 12.34% 最大回撤
    'calmar': 1.23             # 卡玛比率
}
输出：/path/to/ArkStream Written Test Questions/output
```

---

## Technical Details | 技术细节

### 1. Return Calculation | 收益计算

**English:**
```python
# Daily return formula
r_t = ΔPnL_t / E_{t-1}

# Where:
# - ΔPnL_t = PnL_t - PnL_{t-1} (PnL change)
# - E_{t-1} = Equity at previous day
# - Exclude if E_{t-1} < 200 (low equity filter)
```

**中文:**
```python
# 日收益公式
r_t = ΔPnL_t / E_{t-1}

# 其中:
# - ΔPnL_t = PnL_t - PnL_{t-1} (PnL 变化)
# - E_{t-1} = 前一日权益
# - 若 E_{t-1} < 200 则排除 (低权益过滤)
```

### 2. Maximum Drawdown Calculation | 最大回撤计算

**English:**
```python
def max_drawdown(series):
    cum = (1 + series.fillna(0)).cumprod()
    peak = cum.cummax()
    dd = (cum - peak) / peak
    return -dd.min()
```

**中文:**
```python
def max_drawdown(series):
    cum = (1 + series.fillna(0)).cumprod()
    peak = cum.cummax()
    dd = (cum - peak) / peak
    return -dd.min()
```

### 3. Volatility Target Weighting | 波动率目标加权

**English:**
```python
# Inverse volatility weighting
inv_vol = 1 / σ_i
weight_i = inv_vol_i / sum(inv_vol)

# With weight cap
weight_i = min(weight_i, max_weight)
# Renormalize to sum to 1
```

**中文:**
```python
# 逆波动率加权
inv_vol = 1 / σ_i
weight_i = inv_vol_i / sum(inv_vol)

# 权重上限
weight_i = min(weight_i, max_weight)
# 重新归一化使和为 1
```

### 4. Correlation Deduplication | 相关性去重

**English:**
```python
# Iterative selection with correlation threshold
1. Select trader with lowest average correlation
2. Remove all traders with correlation > threshold (0.85)
3. Repeat until no traders remain
4. Return selected list
```

**中文:**
```python
# 迭代选择，使用相关性阈值
1. 选择平均相关性最低的交易员
2. 移除所有相关性 > 阈值 (0.85) 的交易员
3. 重复直到没有交易员剩余
4. 返回入选列表
```

---

## Key Assumptions and Constraints | 关键假设与约束

**English:**
- **Market & Objects**: Based on Hyperliquid perpetual contract account daily equity sequences
- **Execution**: 1 natural day delay for order execution
- **Costs**: 1.5 bps daily fixed cost (slippage, delay, copy trading fees)
- **Constraints**: 
  - Single trader weight cap: 15%
  - No leverage amplification
  - Small gray-scale capital, assuming insignificant capacity constraints
- **Risk Control**: Dual threshold at portfolio and trader levels; circuit breaker/downgrade mechanisms

**中文:**
- **市场与对象**: 基于 Hyperliquid 永续合约账户日级权益序列
- **执行**: 1 个自然日延迟执行
- **成本**: 1.5 bps 日固定成本 (滑点、延迟、跟单费用)
- **约束**: 
  - 单个交易员权重上限：15%
  - 不放大杠杆
  - 灰度资金规模小，假定容量约束不显著
- **风控**: 组合层和交易员层双阈值；熔断/降级机制

---

## Citation | 引用建议

**English:**
```bibtex
@misc{jiang2026arkstream,
  title={ArkStream Written Test Questions: Multi-Trader Portfolio Gray-Scale Strategy},
  author={Jiang, Zixi},
  year={2026},
  note={GitHub repository: https://github.com/YichuanAlex/ArkStream_Written_Test_Questions}
}
```

**中文:**
```bibtex
@misc{jiang2026arkstream,
  title={ArkStream 笔试题：多交易员跟随组合灰度方案},
  author={姜，子溪},
  year={2026},
  note={GitHub 仓库：https://github.com/YichuanAlex/ArkStream_Written_Test_Questions}
}
```

---

## License | 许可证

**English:**
This project is licensed under the MIT License - see the LICENSE file for details.

**中文:**
本项目采用 MIT 许可证 - 详见 LICENSE 文件。

---

## Contact | 联系方式

**English:**
- **Author**: Zixi Jiang (YichuanAlex)
- **Email**: jiangzixi1527435659@gmail.com
- **LinkedIn**: https://www.linkedin.com/in/zixijiang/
- **GitHub**: https://github.com/YichuanAlex

**中文:**
- **作者**: 江子曦 (YichuanAlex)
- **邮箱**: jiangzixi1527435659@gmail.com
- **领英**: https://www.linkedin.com/in/zixijiang/
- **GitHub**: https://github.com/YichuanAlex

---

## Keywords | 关键词

**English:**  
Quantitative Finance, Cryptocurrency Trading, Portfolio Management, Trader Selection, Risk Management, Capital Allocation, Backtesting, Hyperliquid, Copy Trading, Factor Investing

**中文:**  
量化金融、加密货币交易、组合管理、交易员筛选、风险管理、资金配置、回测、Hyperliquid、跟单、因子投资

---

<div align="center">

**Thank you for your interest in this project!**  
**感谢您对本项目的关注!**

⭐ **If you find this project helpful, please give it a star!**  
**如果您觉得本项目有帮助，请给个星星!**

</div>
