
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw/olist")

def load_column(filename, column):
    path = DATA_DIR / filename
    return pd.read_csv(path, usecols=[column])[column]

def check_relationship(
    child_file,
    child_column,
    parent_file,
    parent_column
):
    child = load_column(child_file, child_column)
    parent = load_column(parent_file, parent_column)

    parent_values = set(parent.dropna())

    orphan_records = child[
        child.notna() & ~child.isin(parent_values)
    ]

    print("-" * 60)
    print(f"Child: {child_file}")
    print(f"Parent: {parent_file}")
    print(f"Relationship: {child_column} -> {parent_column}")
    print(f"Child records: {len(child):,}")
    print(f"Parent unique keys: {parent.nunique():,}")
    print(f"Missing child keys: {child.isna().sum():,}")
    print(f"Orphan records: {len(orphan_records):,}")

    if len(orphan_records) == 0:
        print("RESULT: All non-null child keys have a parent.")
    else:
        print("RESULT: Orphan references detected.")

    print("-" * 60)


relationships = [
    (
        "olist_orders_dataset.csv",
        "customer_id",
        "olist_customers_dataset.csv",
        "customer_id"
    ),
    (
        "olist_order_items_dataset.csv",
        "order_id",
        "olist_orders_dataset.csv",
        "order_id"
    ),
    (
        "olist_order_items_dataset.csv",
        "product_id",
        "olist_products_dataset.csv",
        "product_id"
    ),
    (
        "olist_order_items_dataset.csv",
        "seller_id",
        "olist_sellers_dataset.csv",
        "seller_id"
    ),
    (
        "olist_order_payments_dataset.csv",
        "order_id",
        "olist_orders_dataset.csv",
        "order_id"
    ),
    (
        "olist_order_reviews_dataset.csv",
        "order_id",
        "olist_orders_dataset.csv",
        "order_id"
    )
]

print("=" * 60)
print("SHOPSPHERE - RELATIONSHIP PROFILING")
print("=" * 60)

for relationship in relationships:
    check_relationship(*relationship)

print("\nRELATIONSHIP PROFILING COMPLETED")
