# Problem 8

from pathlib import Path

import pandas as pd

DATA = Path.cwd()

# Step 1
reg = pd.read_csv(DATA / "registrations.csv")
print("Duplicated rows:", reg.duplicated().sum())

# Step 2
reg["name"] = reg["name"].str.strip().str.title()
reg["city"] = reg["city"].str.strip().str.title()
print("Duplicated rows:", reg.duplicated().sum())

# Step 3
reg = reg.drop_duplicates().reset_index(drop=True)
print(reg)

# Step 4
print("Sum as text :", reg["fee"].sum())
reg["fee"] = reg["fee"].str.replace("$", "", regex=False).astype(int)
print("Sum as number:", reg["fee"].sum())