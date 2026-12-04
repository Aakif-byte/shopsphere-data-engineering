
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw/olist")

df = pd.read_csv(
    DATA_DIR / "olist_order_reviews_dataset.csv"
)

# Keep records with duplicate review IDs
duplicates = df[
    df["review_id"].duplicated(keep=False)
].copy()

# Analyze each duplicate ID group
analysis = duplicates.groupby("review_id").agg(
    total_records=("review_id", "size"),
    unique_orders=("order_id", "nunique"),
    unique_scores=("review_score", "nunique"),
    unique_messages=("review_comment_message", "nunique")
)

print("=" * 60)
print("DUPLICATE REVIEW PATTERN ANALYSIS")
print("=" * 60)

print("\nTotal duplicate ID groups:")
print(len(analysis))

print("\nGroups with different review scores:")
print((analysis["unique_scores"] > 1).sum())

print("\nGroups with different messages:")
print((analysis["unique_messages"] > 1).sum())

print("\nGroups associated with multiple orders:")
print((analysis["unique_orders"] > 1).sum())

print("\nMaximum records for one review ID:")
print(analysis["total_records"].max())

print("\nDuplicate group summary:")
print(analysis.describe())

print("\nANALYSIS COMPLETED")
