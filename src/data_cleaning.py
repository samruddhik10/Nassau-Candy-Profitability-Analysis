
import pandas as pd
import numpy as np
from pathlib import Path

# ---------------------------------------
# 1. LOAD ORIGINAL DATASET
# ---------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
FILE_PATH = BASE_DIR / "data" / "Nassau Candy Distributor.csv"

df = pd.read_csv(FILE_PATH)

print("\n========== DATASET OVERVIEW ==========")

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head().to_string())

# ---------------------------------------
# 2. DATA TYPES
# ---------------------------------------

print("\n========== DATA TYPES ==========")
print(df.dtypes)

# ---------------------------------------
# 3. MISSING VALUES
# ---------------------------------------

print("\n========== MISSING VALUES ==========")

missing = df.isnull().sum()

print(missing)

print("\nTotal Missing Values:", missing.sum())

# ---------------------------------------
# 4. DUPLICATE RECORDS
# ---------------------------------------

print("\n========== DUPLICATE CHECK ==========")

print("Exact Duplicate Rows:", df.duplicated().sum())

print("Duplicate Row IDs:", df["Row ID"].duplicated().sum())

print("Duplicate Order IDs:", df["Order ID"].duplicated().sum())

# ---------------------------------------
# 5. FINANCIAL VALIDATION
# ---------------------------------------

print("\n========== FINANCIAL VALIDATION ==========")

numeric_columns = ["Sales", "Cost", "Gross Profit", "Units"]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("\nInvalid or Missing Numeric Values:")
print(df[numeric_columns].isnull().sum())

print("\nNegative Sales:", (df["Sales"] < 0).sum())
print("Zero Sales:", (df["Sales"] == 0).sum())

print("Negative Cost:", (df["Cost"] < 0).sum())
print("Zero Cost:", (df["Cost"] == 0).sum())

print("Negative Profit:", (df["Gross Profit"] < 0).sum())
print("Zero Profit:", (df["Gross Profit"] == 0).sum())

print("Zero Units:", (df["Units"] == 0).sum())
print("Negative Units:", (df["Units"] < 0).sum())

# Check Sales - Cost = Gross Profit

df["Calculated Profit"] = df["Sales"] - df["Cost"]

df["Profit Difference"] = (
    df["Gross Profit"] - df["Calculated Profit"]
)

mismatch = ~np.isclose(
    df["Gross Profit"],
    df["Calculated Profit"],
    rtol=0,
    atol=0.01,
    equal_nan=False
)

print("\nProfit Calculation Mismatches:", mismatch.sum())

# ---------------------------------------
# 6. DATE VALIDATION
# ---------------------------------------

print("\n========== DATE VALIDATION ==========")

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

print("Invalid Order Dates:", df["Order Date"].isnull().sum())
print("Invalid Ship Dates:", df["Ship Date"].isnull().sum())

df["Shipping Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

print("\nShipping Days Summary:")
print(df["Shipping Days"].describe())

print(
    "Ship Date Before Order Date:",
    (df["Shipping Days"] < 0).sum()
)

# ---------------------------------------
# 7. PRODUCT AND DIVISION VALIDATION
# ---------------------------------------

print("\n========== PRODUCT ANALYSIS ==========")

print("Unique Products:", df["Product Name"].nunique())

print("\nProducts:")
print(sorted(df["Product Name"].dropna().unique()))

print("\nDivision Counts:")
print(df["Division"].value_counts(dropna=False))

print("\nRegion Counts:")
print(df["Region"].value_counts(dropna=False))

# ---------------------------------------
# 8. OVERALL FINANCIAL SUMMARY
# ---------------------------------------

print("\n========== FINANCIAL SUMMARY ==========")

total_sales = df["Sales"].sum()
total_cost = df["Cost"].sum()
total_profit = df["Gross Profit"].sum()
total_units = df["Units"].sum()

overall_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else 0
)

print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Cost: ${total_cost:,.2f}")
print(f"Total Gross Profit: ${total_profit:,.2f}")
print(f"Total Units: {total_units:,}")
print(f"Overall Gross Margin: {overall_margin:.2f}%")

print("\n========== DATA AUDIT COMPLETED ==========")
