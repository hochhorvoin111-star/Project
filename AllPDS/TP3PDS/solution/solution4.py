# Problem 4

from pathlib import Path

import pandas as pd

DATA = Path.cwd()

# Step 1
df = pd.read_csv(DATA / "students.csv")
print(df["name"].tolist())
print(df[["name", "gpa"]].head(3))

# Step 2
print(df.loc[0:2, ["name", "major"]])

# Step 3
print(df.iloc[-2:, :3])

# Step 4
gpa = df.loc[df["name"] == "Malis", "gpa"].item()
print("GPA of Malis:", gpa)

# Step 5
by_name = df.set_index("name")
print("Rith lives in", by_name.loc["Rith", "city"])