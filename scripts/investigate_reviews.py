
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw/olist")

# Load review dataset
df = pd.read_csv(
    DATA_DIR / "olist_order_reviews_dataset.csv"
)

print("=" * 60)
print("SHOPSPHERE - REVIEW DUPLICATE INVESTIGATION")
print("=" * 60)

# Find duplicated review IDs
duplicates = df[
    df["review_id"].duplicated(keep=False)
].sort_values("review_id")

print("\nTotal review records:", len(df))

print("Unique review IDs:", df["review_id"].nunique())

print("Rows involved in duplicate groups:", len(duplicates))

print("Number of duplicate ID groups:",
      duplicates["review_id"].nunique())

# Display duplicate records
print("\nFirst 20 duplicate records:")

print(
    duplicates[
        [
            "review_id",
            "order_id",
            "review_score",
            "review_comment_title",
            "review_comment_message"
        ]
    ].head(20).to_string(index=False)
)

# Check exact duplicate rows
print("\nCompletely identical duplicate rows:",
      df.duplicated().sum())

# Check whether one review ID belongs to multiple orders
order_counts = (
    duplicates.groupby("review_id")["order_id"].nunique()
)

print("\nDuplicate IDs associated with multiple orders:")
print((order_counts > 1).sum())

print("\nINVESTIGATION COMPLETED")
