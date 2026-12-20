from pathlib import Path

import pandas as pd


# Step 1
def load_sales(path):
    df = pd.read_csv(path)
    df["revenue"] = df["quantity"] * df["unit_price"]
    return df


def total_by_product(df):
    totals = df.groupby("product")["revenue"].sum()
    return totals.sort_values(ascending=False)


# Step 2
def best_seller(df):
    return total_by_product(df).idxmax()


if __name__ == "__main__":
    demo = load_sales(Path(__file__).parent / "sales.csv")
    print("Self-test, best seller:", best_seller(demo))


# Problem 12
from pathlib import Path
import pandas as pd

DATA = Path.cwd()

# Step 3
import sales_utils as su

sales = su.load_sales(DATA / "sales.csv")
print(sales)
print(su.total_by_product(sales))
print("Best seller:", su.best_seller(sales))