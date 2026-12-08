"""Clean and analyze the fictional expense dataset."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

INPUT_FILE = Path("expenses.csv")
OUTPUT_FILE = Path("clean.csv")
TOTALS_FILE = Path("category_totals.csv")
CHART_FILE = Path("category_expenses.png")

REQUIRED_COLUMNS = ["date", "category", "amount", "description"]

def clean_expenses(df: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy; invalid required fields and non-positive amounts are removed."""
    missing_columns = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    result = df[REQUIRED_COLUMNS].copy()
    result["date"] = pd.to_datetime(result["date"], errors="coerce")
    result["category"] = result["category"].astype("string").str.strip()
    result["description"] = result["description"].astype("string").str.strip()
    result["amount"] = pd.to_numeric(result["amount"], errors="coerce")

    # Normalize blank text to missing values.
    result["category"] = result["category"].replace("", pd.NA)
    result["description"] = result["description"].replace("", pd.NA)

    # Remove exact duplicates before filtering invalid rows.
    result = result.drop_duplicates()
    result = result.dropna(subset=["date", "category", "amount"])
    result = result[result["amount"] > 0].copy()

    # Keep a consistent, readable date representation and numeric amount.
    result["date"] = result["date"].dt.strftime("%Y-%m-%d")
    result["amount"] = result["amount"].astype(float)
    return result.reset_index(drop=True)

def analyze_and_save(input_path=INPUT_FILE):
    raw = pd.read_csv(input_path)
    cleaned = clean_expenses(raw)
    cleaned.to_csv(OUTPUT_FILE, index=False)

    totals = (cleaned.groupby("category", as_index=False)["amount"]
              .sum()
              .sort_values("amount", ascending=False))
    totals.to_csv(TOTALS_FILE, index=False)

    plt.figure(figsize=(9, 5))
    plt.bar(totals["category"], totals["amount"])
    plt.title("Total Expenses by Category")
    plt.xlabel("Expense Category")
    plt.ylabel("Total Amount")
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()
    plt.savefig(CHART_FILE, dpi=160)
    plt.close()

    print(f"Input records: {len(raw)}")
    print(f"Clean records: {len(cleaned)}")
    print(f"Records removed: {len(raw) - len(cleaned)}")
    print("\nCategory-wise totals:")
    print(totals.to_string(index=False))
    return cleaned, totals

if __name__ == "__main__":
    analyze_and_save()
