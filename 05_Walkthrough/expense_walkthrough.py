
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

rows = [
    ("T01", "travel", 120),
    ("T02", "food", 80),
    ("T03", "food", None),
    ("T04", "books", 200),
    ("T04", "books", 200),
    ("T05", "food", 80)
]

raw = pd.DataFrame(rows, columns=["id", "category", "amount"])

raw.to_csv("expenses_raw.csv", index=False)

clean = pd.read_csv("expenses_raw.csv")

clean["amount"] = pd.to_numeric(clean["amount"], errors="coerce")

print("Original rows:", len(clean))

clean = clean.drop_duplicates(subset="id").copy()

print("Missing amounts:", clean["amount"].isna().sum())

median = clean["amount"].median()

if pd.isna(median):
    raise ValueError("No observed amounts available")

clean["amount"] = clean["amount"].fillna(median)

summary = clean.groupby("category")["amount"].sum()

print("\nExpense Summary:")
print(summary)

clean.to_csv("expenses_clean.csv", index=False)

summary.plot(kind="bar", ylabel="Amount (INR)",
             title="Expenses by Category")

plt.tight_layout()
plt.savefig("expense_summary.png")
plt.show()

assert Path("expenses_clean.csv").exists()
assert Path("expense_summary.png").exists()

print("\nExpense walkthrough completed!")
