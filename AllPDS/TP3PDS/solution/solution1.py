# Problem 1
from pathlib import Path
import pandas as pd
import numpy as np

DATA = Path.cwd()

# Step 1
prices = pd.read_csv(DATA / "prices.csv", index_col="product")["price"]
print(prices)

# Step 2
print("Price of a pen:", prices["pen"])
print("Number of products:", len(prices))

# Step 3
print("Most expensive:", prices.idxmax(), prices.max())
print("Cheapest :", prices.idxmin(), prices.min())

# Step 4
mean = prices.mean()
print("Mean price:", round(mean, 2))
print("Above the mean:", prices[prices > mean].index.tolist())

# Step 5
print("Pen in riel:", prices["pen"] * 4100)
print("After 10% off:", (prices * 0.9).round(2).tolist())