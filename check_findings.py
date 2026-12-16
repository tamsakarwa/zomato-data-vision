"""Independent re-check of the headline findings, using pandas on the raw files.

Run: pip install pandas, then python check_findings.py
"""
import zipfile
from pathlib import Path

import pandas as pd

data = Path(__file__).parent / "Dataset"


def read_zip(name: str) -> pd.DataFrame:
    with zipfile.ZipFile(data / name) as archive:
        member = next(n for n in archive.namelist() if n.endswith(".csv"))
        return pd.read_csv(archive.open(member), low_memory=False)


orders = pd.read_csv(data / "orders.csv")
users = pd.read_csv(data / "users.csv")
restaurants = read_zip("restaurant.zip")
orders["order_date"] = pd.to_datetime(orders["order_date"], format="mixed")

print(f"Orders {len(orders):,} | Restaurants {len(restaurants):,} | Users {len(users):,}")
print(f"Dates: {orders['order_date'].min():%b %Y} to {orders['order_date'].max():%b %Y}")

days = orders["order_date"].dt.day_name().value_counts()
weekend = days["Saturday"] + days["Sunday"]
print(f"\nOrders by weekday\n{days}\nWeekend share: {weekend / len(orders):.2%}")

spend = orders.groupby("user_id")["sales_amount"].sum().sort_values(ascending=False)
top = spend.head(len(spend) // 100).sum() / spend.sum()
print(f"\nTop 1% of ordering customers: {top:.1%} of sales")

by_income = orders.merge(users, on="user_id").groupby("Monthly Income")["sales_amount"]
print(f"\nOrder value by income\n{by_income.agg(['size', 'mean', 'median']).round(0)}")

joined = orders.merge(restaurants, left_on="r_id", right_on="id")
cuisines = joined["cuisine"].str.split(",").explode().str.strip()
print(f"\nShare of orders by cuisine tag\n{(cuisines.value_counts() / len(joined)).head(5).round(3)}")
