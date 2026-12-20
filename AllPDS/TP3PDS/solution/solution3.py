# Problem 3

from pathlib import Path
import pandas as pd
import numpy as np

DATA = Path.cwd()

# Step 1
df = pd.read_csv(DATA / "students.csv")
print("Shape:", df.shape)

# Step 2
print(df.head(3))

# Step 3
print("Columns:", df.columns.tolist())
print("Students:", len(df))

# Step 4
print(df[["age", "gpa"]].describe().round(2))

# Step 5
print("Majors:", df["major"].unique().tolist())
print(df["major"].value_counts())