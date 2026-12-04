
import pandas as pd
from pathlib import Path

# Project data directory
DATA_DIR = Path("data/raw/olist")

# Find all CSV files
csv_files = list(DATA_DIR.glob("*.csv"))

print("=" * 60)
print("SHOPSPHERE - OLIST DATA PROFILING")
print("=" * 60)

if not csv_files:
    raise FileNotFoundError("No CSV files found in data/raw/olist")

print(f"\nTotal CSV files found: {len(csv_files)}")

for file_path in sorted(csv_files):

    print("\n" + "=" * 60)
    print(f"FILE: {file_path.name}")
    print("=" * 60)

    # Load CSV
    df = pd.read_csv(file_path, low_memory=False)

    # Basic information
    print(f"\nTotal Rows: {df.shape[0]:,}")
    print(f"Total Columns: {df.shape[1]}")

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nFirst 5 Records:")
    print(df.head())

    print("\nMemory Usage:")
    print(f"{df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

print("\n" + "=" * 60)
print("DATA PROFILING COMPLETED")
print("=" * 60)
