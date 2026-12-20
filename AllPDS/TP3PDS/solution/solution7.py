# Problem 7

from pathlib import Path

import pandas as pd

DATA = Path.cwd()

# Step 1
survey = pd.read_csv(DATA / "survey.csv")
print("Missing per column:", survey.isna().sum().to_dict())

# Step 2
holes = survey[survey.isna().any(axis=1)]
print("Rows with holes:", holes["name"].tolist())
print("dropna() keeps", len(survey.dropna()), "of", len(survey), "rows")

# Step 3
survey["age"] = survey["age"].fillna(survey["age"].median())

# Step 4
survey["gpa"] = survey["gpa"].fillna(round(survey["gpa"].mean(), 2))
survey["city"] = survey["city"].fillna(survey["city"].mode()[0])

# Step 5
print(survey)
print("Missing values left:", survey.isna().sum().sum())