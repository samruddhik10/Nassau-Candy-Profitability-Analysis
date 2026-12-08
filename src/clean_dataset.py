
import pandas as pd
import numpy as np
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "Nassau Candy Distributor.csv"
OUTPUT_FILE = BASE_DIR / "data" / "cleaned_nassau_candy.csv"

print("Loading original dataset...")

df = pd.read_csv(INPUT_FILE)

# 1. Standardize column labels
df.columns = df.columns.str.strip()

# 2. Standardize text fields
text_columns = [
    "Order ID",
    "Ship Mode",
    "Country/Region",
    "City",
    "State/Province",
    "Division",
    "Region",
    "Product ID",
    "Product Name"
]

for col in text_columns:
    df[col] = df[col].astype("string").str.strip()

# 3. Convert numeric fields
numeric_columns = [
    "Sales",
    "Cost",
    "Gross Profit",
    "Units"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 4. Convert dates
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

# 5. Calculate shipping days
df["Shipping Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

# 6. Create data quality checks
df["Profit Check"] = np.isclose(
    df["Gross Profit"],
    df["Sales"] - df["Cost"],
    atol=0.01,
    rtol=0
)

# 7. Identify invalid records
invalid_records = (
    df[["Sales", "Cost", "Gross Profit", "Units"]].isna().any(axis=1)
    | df[["Order Date", "Ship Date"]].isna().any(axis=1)
    | (df["Sales"] <= 0)
    | (df["Cost"] < 0)
    | (df["Units"] <= 0)
    | (df["Gross Profit"] <= 0)
    | (df["Shipping Days"] < 0)
    | (~df["Profit Check"])
)

print("\nInvalid records found:", invalid_records.sum())

# Remove only records that fail validation
clean_df = df.loc[~invalid_records].copy()

# 8. Preserve the unusual shipping dates and flag them
clean_df["Shipping Date Review"] = np.where(
    clean_df["Shipping Days"] > 365,
    "Review - over 1 year",
    "Normal range"
)

# 9. Export cleaned dataset
clean_df.to_csv(OUTPUT_FILE, index=False)

print("\n========== CLEANING SUMMARY ==========")

print("Original records:", len(df))
print("Removed invalid records:", invalid_records.sum())
print("Cleaned records:", len(clean_df))

print("\nMissing values after cleaning:")
print(clean_df.isnull().sum().sum())

print("\nDivision distribution:")
print(clean_df["Division"].value_counts())

print("\nShipping date review:")
print(clean_df["Shipping Date Review"].value_counts())

print("\nCleaned dataset saved successfully!")
print("File:", OUTPUT_FILE)
