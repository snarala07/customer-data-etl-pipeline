from pathlib import Path
import pandas as pd

print("=" * 50)
print("Starting Customer Data ETL Pipeline")
print("=" * 50)

project_root = Path(__file__).resolve().parent.parent

raw_file = project_root / "data" / "raw" / "customer_data.csv"

processed_dir = project_root / "data" / "processed"

output_file = processed_dir / "customer_data_cleaned.csv"

processed_dir.mkdir(parents=True, exist_ok=True)

# Extract
df = pd.read_csv(raw_file)

print(f"Raw Records: {len(df)}")

# Transform
df = df.drop_duplicates(subset=["name", "city"])

df["salary"] = df["salary"].fillna(0)

df["salary"] = df["salary"].astype(float)

print(f"Processed Records: {len(df)}")

# Load
df.to_csv(output_file, index=False)

print("ETL Pipeline Completed Successfully")
print(f"Output File: {output_file}")

print("\nPreview:")
print(df.head())