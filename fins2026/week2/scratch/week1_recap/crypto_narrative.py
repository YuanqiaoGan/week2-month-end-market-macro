"""Week 1 revision: daily OHLCV crypto panel — exploration and narrative.

Reads the live crypto panel, inspects columns and dates, builds two
figures and one summary table, and saves outputs to the existing figures
folder.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# ── paths ──────────────────────────────────────────────────────────────

DATA_URL = "https://openbondassetpricing.com/wp-content/uploads/2026/06/crypto_panel.csv"

OUTPUT_DIR = Path("fins2026") / "week2" / "scratch" / "week1_recap"
FIGURE_DIR = OUTPUT_DIR / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

TRADING_DAYS_PER_YEAR = 365

# ── 1. Load ────────────────────────────────────────────────────────────

raw = pd.read_csv(DATA_URL)
raw["date"] = pd.to_datetime(raw["date"])
raw = raw.sort_values(["ticker", "date"]).reset_index(drop=True)

print("=" * 60)
print("CRYPTO PANEL — INITIAL EXPLORATION")
print("=" * 60)
print(f"Shape:               {raw.shape}")
print(f"Date range:          {raw['date'].min():%Y-%m-%d} to {raw['date'].max():%Y-%m-%d}")
print(f"Tickers:             {sorted(raw['ticker'].unique())}")
print(f"Columns:             {list(raw.columns)}")
print(f"Missing values:      {raw.isna().sum().sum()}")
print()

# ── 2. Feature engineering ─────────────────────────────────────────────

raw["daily_return"] = raw.groupby("ticker")["close"].pct_change()
raw["dollar_volume"] = raw["usd_volume"]

# ── 3. Per-ticker summary statistics ───────────────────────────────────

stats = raw.groupby("ticker").agg(
    avg_daily_return=("daily_return", "mean"),
    daily_vol=("daily_return", "std"),
    avg_volume_usd=("dollar_volume", "mean"),
    observations=("daily_return", "count"),
)

stats["annualized_return_pct"] = stats["avg_daily_return"] * TRADING_DAYS_PER_YEAR * 100
stats["annualized_vol_pct"] = stats["daily_vol"] * (TRADING_DAYS_PER_YEAR**0.5) * 100
stats["sharpe_rf0"] = (
    stats["avg_daily_return"] / stats["daily_vol"] * (TRADING_DAYS_PER_YEAR**0.5)
)

# Max drawdown per ticker
def max_drawdown(group):
    cummax = group["close"].cummax()
    drawdown = (group["close"] / cummax - 1)
    return drawdown.min()

mdd = raw.groupby("ticker").apply(max_drawdown, include_groups=False).rename("max_drawdown_pct")
stats = stats.join(mdd)
stats["max_drawdown_pct"] = (stats["max_drawdown_pct"] * 100).round(1)

summary = stats[
    [
        "observations",
        "annualized_return_pct",
        "annualized_vol_pct",
        "sharpe_rf0",
        "avg_volume_usd",
        "max_drawdown_pct",
    ]
].round(2)

summary.columns = [
    "Observations",
    "Ann. return (%)",
    "Ann. volatility (%)",
    "Sharpe (rf=0)",
    "Avg daily volume (USD)",
    "Max drawdown (%)",
]

print("=" * 60)
print("SUMMARY TABLE")
print("=" * 60)
print(summary.to_string())
print()
summary.to_csv(FIGURE_DIR / "crypto_summary_table.csv")

# ── 4. Figure 1: Cumulative wealth path (growth of $1) ─────────────────

close_wide = raw.pivot_table(index="date", columns="ticker", values="close")
cumulative = (close_wide / close_wide.iloc[0])

plt.figure(figsize=(10, 6))
cumulative.plot(ax=plt.gca(), linewidth=1.5)
plt.title("Growth of $1 invested in major crypto assets from 2020")
plt.ylabel("Value of $1 investment")
plt.xlabel("Date")
plt.legend(title="Asset")
plt.tight_layout()
plt.savefig(FIGURE_DIR / "crypto_cumulative_wealth.png", dpi=150)
plt.close()

print("Saved: crypto_cumulative_wealth.png")

# ── 5. Figure 2: Risk-return scatter ───────────────────────────────────

plt.figure(figsize=(8, 6))
scatter_data = stats.copy()
scatter_data["avg_vol_billions"] = scatter_data["avg_volume_usd"] / 1e9

for ticker in scatter_data.index:
    row = scatter_data.loc[ticker]
    plt.scatter(
        row["annualized_vol_pct"],
        row["annualized_return_pct"],
        s=row["avg_vol_billions"] * 80,
        alpha=0.7,
        label=ticker,
    )
    plt.text(
        row["annualized_vol_pct"] + 1.5,
        row["annualized_return_pct"],
        ticker,
        fontsize=9,
        va="center",
    )

plt.title("Risk versus return for crypto assets (2020–2026)")
plt.xlabel("Annualized volatility (%)")
plt.ylabel("Annualized return (%)")
plt.tight_layout()
plt.savefig(FIGURE_DIR / "crypto_risk_return_scatter.png", dpi=150)
plt.close()

print("Saved: crypto_risk_return_scatter.png")
print()
print("Done — both figures and the summary table are in:")
print(FIGURE_DIR)
