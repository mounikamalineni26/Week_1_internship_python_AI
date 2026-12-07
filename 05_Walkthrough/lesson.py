
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def clean(frame):
    frame = frame.drop_duplicates().copy()
    frame["hours"] = frame["hours"].fillna(frame["hours"].median())
    return frame

raw = pd.DataFrame({
    "hours": [2, 4, None, 6, 6],
    "score": [45, 65, 70, 85, 85]
})

df = clean(raw)

print("Cleaned DataFrame:")
print(df)

print("\nAverage score:", np.array(df["score"]).mean())

sns.scatterplot(data=df, x="hours", y="score")
plt.title("Study Hours vs Score")
plt.savefig("lesson_scores.png")
plt.show()
