
import pandas as pd

# 1. Creating a Series
marks = pd.Series([85, 90, 78, 95, 88])

print("Series:")
print(marks)

# 2. Creating a DataFrame
data = {
    "Name": ["Anu", "Bala", "Charan", "Divya", "Esha"],
    "Age": [20, 21, 20, 22, 21],
    "Marks": [85, 90, 78, 95, 88],
    "Department": ["CSE", "AI", "CSE", "AI", "CSE"]
}

df = pd.DataFrame(data)

print("\nDataFrame:")
print(df)

# 3. Inspecting the dataset
print("\nFirst five rows:")
print(df.head())

print("\nDataset information:")
df.info()

print("\nStatistical summary:")
print(df.describe())

print("\nShape:", df.shape)
print("\nColumns:", df.columns.tolist())

# 4. Selecting columns
print("\nMarks column:")
print(df["Marks"])

print("\nMultiple columns:")
print(df[["Name", "Marks"]])

# 5. Filtering rows
print("\nStudents with marks above 85:")
print(df[df["Marks"] > 85])

# 6. Missing values and duplicates
df.loc[2, "Marks"] = None
df.loc[4] = df.loc[3]

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates().copy()

# Fill missing marks with median
df["Marks"] = df["Marks"].fillna(df["Marks"].median())

print("\nCleaned DataFrame:")
print(df)

# 7. Grouping
print("\nAverage marks by department:")
print(df.groupby("Department")["Marks"].mean())

# 8. Save and read CSV
df.to_csv("students.csv", index=False)

loaded_df = pd.read_csv("students.csv")

print("\nLoaded CSV:")
print(loaded_df)
