# Problem 5

from pathlib import Path

import pandas as pd

DATA = Path.cwd()

# Step 1
df = pd.read_csv(DATA / "students.csv")
print(df[df["gpa"] >= 3.7][["name", "gpa"]])

# Step 2
cs_young = df[(df["major"] == "CS") & (df["age"] < 22)]
print(cs_young[["name", "major", "age"]])

# Step 3
south = df[df["city"].isin(["Siem Reap", "Kampot"])]
print("Siem Reap or Kampot:", south["name"].tolist())

# Step 4
print(df.sort_values("gpa", ascending=False).head(3)[["name", "gpa"]])

# Step 5
ranked = df.sort_values(["major", "gpa"], ascending=[True, False])
print(ranked["name"].tolist())