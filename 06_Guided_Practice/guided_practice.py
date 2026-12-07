
# WEEK 01 - GUIDED PRACTICE
# Exercises 1.1 to 1.4

import numpy as np
import pandas as pd

# -----------------------------------
# 1.1 Validate Attendance
# -----------------------------------

def attendance_percentage(present, total):
    if total <= 0:
        raise ValueError("Total must be positive")
    if not 0 <= present <= total:
        raise ValueError("Invalid attendance count")
    return (present / total) * 100

print("1.1 ATTENDANCE VALIDATION")

rate = attendance_percentage(19, 25)
print("19/25:", rate, "Eligible" if rate >= 75 else "Not eligible")

rate = attendance_percentage(18, 25)
print("18/25:", rate, "Eligible" if rate >= 75 else "Not eligible")

# Boundary test
rate = attendance_percentage(15, 20)
print("15/20:", rate, "Eligible" if rate >= 75 else "Not eligible")


# -----------------------------------
# 1.2 Frequency Dictionary
# -----------------------------------

print("\n1.2 FREQUENCY DICTIONARY")

categories = ["travel", "food", "travel", "books", "food", "food"]

frequency = {}

for category in categories:
    frequency[category] = frequency.get(category, 0) + 1

print("Original frequency:", frequency)

categories.append("books")

frequency = {}

for category in categories:
    frequency[category] = frequency.get(category, 0) + 1

print("Updated frequency:", frequency)
print("Total observations:", sum(frequency.values()))


# -----------------------------------
# 1.3 NumPy Array Indexing
# -----------------------------------

print("\n1.3 NUMPY INDEXING")

matrix = np.array([
    [1, 8],
    [2, 9],
    [3, 10]
])

print("Matrix:\n", matrix)
print("Last row:", matrix[-1])
print("Second column:", matrix[:, 1])

column_slice = matrix[:, 1:2]
print("Column slice:\n", column_slice)
print("Column slice shape:", column_slice.shape)

first_two = matrix[:2, 0:1]
print("First two rows, first column:\n", first_two)
print("Shape:", first_two.shape)


# -----------------------------------
# 1.4 Axis Reductions
# -----------------------------------

print("\n1.4 AXIS REDUCTIONS")

matrix = np.array([
    [4, 6, 8],
    [1, 3, 5]
])

print("Column sums:", np.sum(matrix, axis=0))
print("Row sums:", np.sum(matrix, axis=1))
print("Overall sum:", np.sum(matrix))

transposed = matrix.T
print("Transposed matrix:\n", transposed)
print("Transposed axis-zero sums:", np.sum(transposed, axis=0))



# -----------------------------------
# 1.5 Grouped Revenue
# -----------------------------------

print("\n1.5 GROUPED REVENUE")

sales = pd.DataFrame({
    "item": ["A", "B", "A"],
    "quantity": [2, 1, 3],
    "price": [40, 100, 20]
})

sales["revenue"] = sales["quantity"] * sales["price"]

print("Original revenue:")
print(sales.groupby("item")["revenue"].sum())

# Controlled variation: add B, quantity 2, price 30
new_sale = pd.DataFrame({
    "item": ["B"],
    "quantity": [2],
    "price": [30]
})

sales = pd.concat([sales, new_sale], ignore_index=True)
sales["revenue"] = sales["quantity"] * sales["price"]

print("After adding new sale:")
print(sales.groupby("item")["revenue"].sum())
print("Total revenue:", sales["revenue"].sum())


# -----------------------------------
# 1.6 Missing Values vs Zero
# -----------------------------------

print("\n1.6 MISSING VALUES VS ZERO")

amounts = pd.Series([0, 20, None, 40])

print("Missing values:", amounts.isna().sum())

median = amounts.median()
cleaned = amounts.fillna(median)

print("Median:", median)
print("Cleaned values:", cleaned.tolist())
print("Total:", cleaned.sum())

# All-missing test
all_missing = pd.Series([None, None, None])

if all_missing.notna().any():
    print("Median:", all_missing.median())
else:
    print("Cannot calculate median: all values are missing")


# -----------------------------------
# 1.7 Feature Contract
# -----------------------------------

print("\n1.7 FEATURE CONTRACT")

trip = {
    "length_m": 1500,
    "speed_kmh": 30,
    "trip_id": 77,
    "duration_minutes": 3
}

distance_km = trip["length_m"] / 1000

features = ["distance_km", "speed_kmh"]
target = "duration_minutes"
excluded = ["trip_id", "end_time"]

print("Distance in km:", distance_km)
print("Features:", features)
print("Target:", target)
print("Excluded columns:", excluded)


# -----------------------------------
# 1.8 Chart Selection
# -----------------------------------

print("\n1.8 CHART SELECTION")

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
daily_counts = [5, 12, 7, 9, 0]

durations = [3, 5, 8, 8, 12]

print("Day with greatest count:", days[daily_counts.index(max(daily_counts))])
print("Frequency of duration 8:", durations.count(8))

import matplotlib.pyplot as plt

plt.figure(figsize=(7, 4))
plt.plot(days, daily_counts, marker="o")
plt.title("Daily Ticket Counts")
plt.xlabel("Day")
plt.ylabel("Number of Tickets")
plt.tight_layout()
plt.savefig("daily_ticket_counts.png")
plt.close()

plt.figure(figsize=(7, 4))
plt.hist(durations, bins=5, edgecolor="black")
plt.title("Ticket Duration Distribution")
plt.xlabel("Duration")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("ticket_duration_histogram.png")
plt.close()

print("Both charts saved successfully!")
