
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
DATA_PATH = Path("data/cleaned_nassau_candy.csv")
REPORT_DIR = Path("reports")
CHART_DIR = REPORT_DIR / "eda_charts"

REPORT_DIR.mkdir(exist_ok=True)
CHART_DIR.mkdir(exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_PATH)

df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="mixed", dayfirst=False
)

# -------------------------------
# 1. PRODUCT PROFITABILITY
# -------------------------------

products = (
    df.groupby(["Product ID", "Product Name", "Division"])
    .agg(
        Sales=("Sales", "sum"),
        Cost=("Cost", "sum"),
        Gross_Profit=("Gross Profit", "sum"),
        Units=("Units", "sum")
    )
    .reset_index()
)

products["Gross_Margin"] = (
    products["Gross_Profit"] / products["Sales"] * 100
)

products["Profit_Per_Unit"] = (
    products["Gross_Profit"] / products["Units"]
)

total_profit = products["Gross_Profit"].sum()
total_revenue = products["Sales"].sum()

products["Revenue_Contribution"] = (
    products["Sales"] / total_revenue * 100
)

products["Profit_Contribution"] = (
    products["Gross_Profit"] / total_profit * 100
)

# Margin categories: analytical thresholds, not industry standards
products["Margin_Risk"] = pd.cut(
    products["Gross_Margin"],
    bins=[-float("inf"), 30, 50, float("inf")],
    labels=["High Risk", "Moderate Margin", "Healthy Margin"]
)

# -------------------------------
# 2. PROFIT PARETO ANALYSIS
# -------------------------------

pareto = products.sort_values(
    "Gross_Profit", ascending=False
).copy()

pareto["Cumulative_Profit"] = (
    pareto["Gross_Profit"].cumsum()
)

pareto["Cumulative_Profit_Percentage"] = (
    pareto["Cumulative_Profit"] / total_profit * 100
)

pareto["Cumulative_Revenue_Percentage"] = (
    pareto["Sales"].cumsum() / total_revenue * 100
)

pareto["Within_80_Percent_Profit"] = (
    pareto["Cumulative_Profit_Percentage"] <= 80
)

# Include the product that crosses the 80% threshold
crossing_index = pareto[
    "Cumulative_Profit_Percentage"
].ge(80).idxmax()

pareto.loc[crossing_index, "Within_80_Percent_Profit"] = True

pareto.to_csv(
    REPORT_DIR / "profit_pareto.csv", index=False
)

# -------------------------------
# 3. MONTHLY PRODUCT MARGIN
# -------------------------------

df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_product = (
    df.groupby(["Product Name", "Month"])
    .agg(
        Monthly_Sales=("Sales", "sum"),
        Monthly_Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

monthly_product["Monthly_Margin"] = (
    monthly_product["Monthly_Profit"]
    / monthly_product["Monthly_Sales"] * 100
)

volatility = (
    monthly_product.groupby("Product Name")
    .agg(
        Active_Months=("Monthly_Margin", "count"),
        Average_Monthly_Margin=("Monthly_Margin", "mean"),
        Margin_Volatility=("Monthly_Margin", "std"),
        Minimum_Monthly_Margin=("Monthly_Margin", "min"),
        Maximum_Monthly_Margin=("Monthly_Margin", "max")
    )
    .reset_index()
)

# -------------------------------
# 4. COMBINED PRODUCT DIAGNOSTICS
# -------------------------------

diagnostics = products.merge(
    volatility, on="Product Name", how="left"
)

diagnostics.to_csv(
    REPORT_DIR / "profitability_diagnostics.csv",
    index=False
)

monthly_product.to_csv(
    REPORT_DIR / "monthly_product_margin.csv",
    index=False
)

# -------------------------------
# 5. PARETO CHART
# -------------------------------

fig, ax1 = plt.subplots(figsize=(12, 6))

ax1.bar(
    pareto["Product Name"],
    pareto["Gross_Profit"]
)

ax1.set_ylabel("Gross Profit ($)")
ax1.set_xlabel("Products")
ax1.tick_params(axis="x", rotation=70)

ax2 = ax1.twinx()

ax2.plot(
    range(len(pareto)),
    pareto["Cumulative_Profit_Percentage"],
    marker="o"
)

ax2.axhline(
    80, linestyle="--", label="80% Profit Threshold"
)

ax2.set_ylabel("Cumulative Profit (%)")
ax2.set_ylim(0, 110)
ax2.legend(loc="upper left")

plt.title("Product Profit Concentration - Pareto Analysis")
plt.tight_layout()

plt.savefig(
    CHART_DIR / "profit_pareto.png",
    dpi=300
)

plt.close()

# -------------------------------
# 6. DISPLAY RESULTS
# -------------------------------

print("\n===== PROFIT PARETO ANALYSIS =====")

print(
    pareto[
        [
            "Product Name",
            "Gross_Profit",
            "Profit_Contribution",
            "Cumulative_Profit_Percentage",
            "Within_80_Percent_Profit"
        ]
    ].to_string(index=False)
)

print("\n===== PRODUCT MARGIN RISK =====")

print(
    diagnostics[
        [
            "Product Name",
            "Gross_Margin",
            "Profit_Per_Unit",
            "Profit_Contribution",
            "Margin_Risk"
        ]
    ].sort_values("Gross_Margin").to_string(index=False)
)

print("\n===== MARGIN VOLATILITY =====")

print(
    volatility.sort_values(
        "Margin_Volatility", ascending=False
    ).to_string(index=False)
)

print("\nAnalysis completed successfully!")
print("Reports saved in the reports folder.")
