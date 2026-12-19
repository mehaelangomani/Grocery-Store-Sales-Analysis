"""Generate four sales charts using Matplotlib.

Run from the repository root:
    python visualizations/create_charts.py
Input: data/cleaned_sales.csv
Output: static/charts/*.png
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "cleaned_sales.csv"
OUTPUT_DIR = ROOT / "static" / "charts"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)
required = {"Branch", "Product line", "Payment", "City", "Total", "gross income"}
missing = required.difference(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {sorted(missing)}")
if df.empty:
    raise ValueError("The cleaned dataset is empty.")

def save_bar(series, filename, title, xlabel, ylabel, horizontal=False, money=False):
    fig, ax = plt.subplots(figsize=(11, 6))
    values = series.values
    labels = [f"{v:,.2f}" if money else f"{v:,.0f}" for v in values]
    if horizontal:
        bars = ax.barh(series.index.astype(str), values)
        ax.invert_yaxis()
        ax.bar_label(bars, labels=labels, padding=4)
    else:
        bars = ax.bar(series.index.astype(str), values)
        ax.bar_label(bars, labels=labels, padding=4)
    ax.set(title=title, xlabel=xlabel, ylabel=ylabel)
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / filename, dpi=160, bbox_inches="tight")
    plt.close(fig)

save_bar(df.groupby("Branch")["Total"].sum().sort_values(ascending=False),
         "sales_by_branch.png", "Total Sales by Branch", "Branch", "Total Sales", money=True)
save_bar(df.groupby("Product line")["Total"].sum().sort_values(ascending=False),
         "sales_by_product_line.png", "Total Sales by Product Line", "Total Sales", "Product Line",
         horizontal=True, money=True)
save_bar(df["Payment"].value_counts(), "transactions_by_payment.png",
         "Transactions by Payment Method", "Payment Method", "Number of Transactions")
save_bar(df.groupby("City")["gross income"].sum().sort_values(ascending=False),
         "gross_income_by_city.png", "Gross Income by City", "City", "Gross Income", money=True)

print(f"Created four charts in {OUTPUT_DIR}")
