
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# =====================================
# 1. PROJECT PATHS
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "cleaned_nassau_candy.csv"

REPORT_DIR = BASE_DIR / "reports"
CHART_DIR = REPORT_DIR / "eda_charts"

CHART_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

# =====================================
# 2. LOAD DATA
# =====================================

df = pd.read_csv(DATA_FILE)

df["Order Date"] = pd.to_datetime(df["Order Date"])

print("\n========== EDA ANALYSIS ==========")

print("Total Records:", len(df))

# =====================================
# 3. OVERALL BUSINESS SUMMARY
# =====================================

total_sales = df["Sales"].sum()
total_profit = df["Gross Profit"].sum()
total_cost = df["Cost"].sum()
total_units = df["Units"].sum()

overall_margin = total_profit / total_sales * 100

print("\n========== BUSINESS SUMMARY ==========")

print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Total Cost: ${total_cost:,.2f}")
print(f"Total Units: {total_units:,}")
print(f"Gross Margin: {overall_margin:.2f}%")

# =====================================
# 4. PRODUCT-LEVEL ANALYSIS
# =====================================

product_analysis = df.groupby(
    ["Product ID", "Product Name", "Division"],
    as_index=False
).agg(
    Sales=("Sales", "sum"),
    Cost=("Cost", "sum"),
    Gross_Profit=("Gross Profit", "sum"),
    Units=("Units", "sum")
)

product_analysis["Gross_Margin"] = (
    product_analysis["Gross_Profit"]
    / product_analysis["Sales"] * 100
)

product_analysis["Profit_Per_Unit"] = (
    product_analysis["Gross_Profit"]
    / product_analysis["Units"]
)

product_analysis["Revenue_Contribution"] = (
    product_analysis["Sales"] / total_sales * 100
)

product_analysis["Profit_Contribution"] = (
    product_analysis["Gross_Profit"] / total_profit * 100
)

product_analysis = product_analysis.sort_values(
    "Gross_Profit", ascending=False
)

product_analysis.to_csv(
    REPORT_DIR / "product_analysis.csv",
    index=False
)

print("\n========== TOP 10 PRODUCTS BY PROFIT ==========")

print(
    product_analysis[
        ["Product Name", "Sales", "Gross_Profit", "Gross_Margin"]
    ].head(10).to_string(index=False)
)

print("\n========== BOTTOM 10 PRODUCTS BY PROFIT ==========")

print(
    product_analysis[
        ["Product Name", "Sales", "Gross_Profit", "Gross_Margin"]
    ].tail(10).to_string(index=False)
)

# =====================================
# 5. DIVISION-LEVEL ANALYSIS
# =====================================

division_analysis = df.groupby(
    "Division",
    as_index=False
).agg(
    Sales=("Sales", "sum"),
    Cost=("Cost", "sum"),
    Gross_Profit=("Gross Profit", "sum"),
    Units=("Units", "sum")
)

division_analysis["Gross_Margin"] = (
    division_analysis["Gross_Profit"]
    / division_analysis["Sales"] * 100
)

division_analysis["Revenue_Contribution"] = (
    division_analysis["Sales"] / total_sales * 100
)

division_analysis["Profit_Contribution"] = (
    division_analysis["Gross_Profit"] / total_profit * 100
)

# Average transaction-level margin, separately from weighted margin
df["Record_Margin"] = df["Gross Profit"] / df["Sales"] * 100

average_margin = df.groupby("Division")[
    "Record_Margin"
].mean().rename("Average_Record_Margin")

division_analysis = division_analysis.merge(
    average_margin,
    on="Division"
)

division_analysis.to_csv(
    REPORT_DIR / "division_analysis.csv",
    index=False
)

print("\n========== DIVISION ANALYSIS ==========")
print(division_analysis.to_string(index=False))

# =====================================
# 6. REGION-LEVEL ANALYSIS
# =====================================

region_analysis = df.groupby(
    "Region",
    as_index=False
).agg(
    Sales=("Sales", "sum"),
    Gross_Profit=("Gross Profit", "sum"),
    Cost=("Cost", "sum")
)

region_analysis["Gross_Margin"] = (
    region_analysis["Gross_Profit"]
    / region_analysis["Sales"] * 100
)

region_analysis.to_csv(
    REPORT_DIR / "region_analysis.csv",
    index=False
)

print("\n========== REGION ANALYSIS ==========")
print(region_analysis.to_string(index=False))

# =====================================
# 7. STATE-LEVEL ANALYSIS
# =====================================

state_analysis = df.groupby(
    "State/Province",
    as_index=False
).agg(
    Sales=("Sales", "sum"),
    Gross_Profit=("Gross Profit", "sum"),
    Units=("Units", "sum")
)

state_analysis["Gross_Margin"] = (
    state_analysis["Gross_Profit"]
    / state_analysis["Sales"] * 100
)

state_analysis.to_csv(
    REPORT_DIR / "state_analysis.csv",
    index=False
)

print("\n========== TOP 10 STATES BY SALES ==========")

print(
    state_analysis.sort_values(
        "Sales", ascending=False
    ).head(10).to_string(index=False)
)

# =====================================
# 8. MONTHLY SALES AND PROFIT TREND
# =====================================

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_analysis = df.groupby(
    "Month", as_index=False
).agg(
    Sales=("Sales", "sum"),
    Gross_Profit=("Gross Profit", "sum")
)

monthly_analysis["Month"] = (
    monthly_analysis["Month"].astype(str)
)

monthly_analysis.to_csv(
    REPORT_DIR / "monthly_analysis.csv",
    index=False
)

print("\n========== MONTHLY ANALYSIS ==========")
print(monthly_analysis.to_string(index=False))

# =====================================
# 9. CHART 1 - PRODUCT PROFIT
# =====================================

top_products = product_analysis.head(10)

plt.figure(figsize=(12, 7))

sns.barplot(
    data=top_products,
    x="Gross_Profit",
    y="Product Name"
)

plt.title("Top 10 Products by Gross Profit")
plt.xlabel("Gross Profit ($)")
plt.ylabel("Product")

plt.tight_layout()
plt.savefig(CHART_DIR / "top_products_profit.png")
plt.close()

# =====================================
# 10. CHART 2 - DIVISION SALES VS PROFIT
# =====================================

division_plot = division_analysis.melt(
    id_vars="Division",
    value_vars=["Sales", "Gross_Profit"],
    var_name="Metric",
    value_name="Amount"
)

plt.figure(figsize=(10, 6))

sns.barplot(
    data=division_plot,
    x="Division",
    y="Amount",
    hue="Metric"
)

plt.title("Division-wise Sales vs Gross Profit")
plt.ylabel("Amount ($)")

plt.tight_layout()
plt.savefig(CHART_DIR / "division_sales_profit.png")
plt.close()

# =====================================
# 11. CHART 3 - DIVISION MARGIN
# =====================================

plt.figure(figsize=(9, 6))

sns.barplot(
    data=division_analysis,
    x="Division",
    y="Gross_Margin"
)

plt.title("Gross Margin by Division")
plt.ylabel("Gross Margin (%)")

plt.tight_layout()
plt.savefig(CHART_DIR / "division_margin.png")
plt.close()

# =====================================
# 12. CHART 4 - COST VS SALES
# =====================================

plt.figure(figsize=(10, 7))

sns.scatterplot(
    data=product_analysis,
    x="Sales",
    y="Cost",
    hue="Division",
    size="Gross_Profit",
    sizes=(50, 500)
)

plt.title("Product Cost vs Sales")
plt.xlabel("Sales ($)")
plt.ylabel("Cost ($)")

plt.tight_layout()
plt.savefig(CHART_DIR / "cost_vs_sales.png")
plt.close()

# =====================================
# 13. CHART 5 - MONTHLY TREND
# =====================================

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_analysis["Month"],
    monthly_analysis["Sales"],
    marker="o",
    label="Sales"
)

plt.plot(
    monthly_analysis["Month"],
    monthly_analysis["Gross_Profit"],
    marker="o",
    label="Gross Profit"
)

plt.title("Monthly Sales and Profit Trend")
plt.xlabel("Month")
plt.ylabel("Amount ($)")
plt.xticks(rotation=45)
plt.legend()

plt.tight_layout()
plt.savefig(CHART_DIR / "monthly_trend.png")
plt.close()

# =====================================
# 14. COMPLETION
# =====================================

print("\n========== EDA COMPLETED ==========")

print("Product analysis saved.")
print("Division analysis saved.")
print("Region analysis saved.")
print("State analysis saved.")
print("Monthly analysis saved.")

print("\nCharts saved in:", CHART_DIR)
print("\nAll EDA reports generated successfully!")
