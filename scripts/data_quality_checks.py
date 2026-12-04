
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw/olist")

def check_primary_key(filename, column):

    df = pd.read_csv(
        DATA_DIR / filename,
        usecols=[column]
    )

    total_records = len(df)
    unique_records = df[column].nunique()
    duplicate_count = df[column].duplicated().sum()
    null_count = df[column].isnull().sum()

    print("\n" + "=" * 55)
    print(f"DATA QUALITY CHECK: {filename}")
    print("=" * 55)

    print(f"Total records: {total_records:,}")
    print(f"Unique keys: {unique_records:,}")
    print(f"Duplicate keys: {duplicate_count:,}")
    print(f"Null keys: {null_count:,}")

    if duplicate_count == 0 and null_count == 0:
        print("RESULT: PASSED")
    else:
        print("RESULT: FAILED")

primary_keys = [
    ("olist_customers_dataset.csv", "customer_id"),
    ("olist_orders_dataset.csv", "order_id"),
    ("olist_products_dataset.csv", "product_id"),
    ("olist_sellers_dataset.csv", "seller_id"),
    ("olist_order_reviews_dataset.csv", "review_id")
]

print("SHOPSPHERE - PRIMARY KEY VALIDATION")

for filename, column in primary_keys:
    check_primary_key(filename, column)

print("\nPRIMARY KEY VALIDATION COMPLETED")
