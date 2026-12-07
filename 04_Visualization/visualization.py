
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Sample student dataset
data = {
    "Name": ["Anu", "Bala", "Charan", "Divya", "Esha"],
    "Marks": [85, 90, 78, 95, 88],
    "Hours": [2, 4, 1, 5, 3],
    "Department": ["CSE", "AI", "CSE", "AI", "CSE"]
}

df = pd.DataFrame(data)

# 1. Bar Chart
plt.figure(figsize=(7, 4))
plt.bar(df["Name"], df["Marks"])
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.show()

# 2. Histogram
plt.figure(figsize=(7, 4))
plt.hist(df["Marks"], bins=5, edgecolor="black")
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("histogram.png")
plt.show()

# 3. Scatter Plot using Seaborn
plt.figure(figsize=(7, 4))
sns.scatterplot(data=df, x="Hours", y="Marks", hue="Department")
plt.title("Study Hours vs Marks")
plt.tight_layout()
plt.savefig("scatter_plot.png")
plt.show()

print("All three visualizations created successfully!")
