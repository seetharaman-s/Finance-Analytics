#Step 1 — Load Your Data

import pandas as pd

# Load a CSV file
df = pd.read_csv("finance_sample_data.csv")

# Always check what you loaded first
print(df.shape)        # → (rows, columns) e.g. (1500, 8)
print(df.columns)      # → column names
print(df.head())       # → first 5 rows
print(df.dtypes)       # → data types of each column

#Step 2 — Clean Your Data

# ── Check for problems first ──
print(df.isnull().sum())       # Count missing values per column
print(df.duplicated().sum())   # Count duplicate rows

# ── Fix them ──

# Option A: Drop rows with ANY missing values
df = df.dropna()

# Option B: Fill missing values (better for numbers)
df["amount"].fillna(0, inplace=True)

# Drop exact duplicate rows
df = df.drop_duplicates()

# Fix date column (very common issue)
df["date"] = pd.to_datetime(df["date"])

# Fix a text column (remove extra spaces)
df["category"] = df["category"].str.strip()

print(f"Clean data: {df.shape[0]} rows remaining")