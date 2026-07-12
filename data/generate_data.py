import numpy as np
import pandas as pd

np.random.seed(42)

n = 2000
regions = ["South", "North", "East", "West"]
categories = ["Electronics", "Clothing", "Groceries", "Home & Furniture", "Beauty"]
channels = ["Online", "In-Store"]

dates = pd.date_range("2024-01-01", "2025-12-31", freq="D")
sample_dates = np.random.choice(dates, n)

df = pd.DataFrame({
    "OrderDate": sample_dates,
    "Region": np.random.choice(regions, n, p=[0.3, 0.25, 0.25, 0.2]),
    "Category": np.random.choice(categories, n, p=[0.25, 0.2, 0.25, 0.15, 0.15]),
    "Channel": np.random.choice(channels, n, p=[0.6, 0.4]),
    "UnitsSold": np.random.randint(1, 12, n),
})

base_price = {
    "Electronics": 220, "Clothing": 45, "Groceries": 15,
    "Home & Furniture": 150, "Beauty": 30
}
df["UnitPrice"] = df["Category"].map(base_price) * np.random.uniform(0.8, 1.3, n)
df["Discount"] = np.round(np.random.choice([0, 0.05, 0.1, 0.15, 0.2], n, p=[0.4,0.2,0.2,0.15,0.05]), 2)
df["Revenue"] = np.round(df["UnitsSold"] * df["UnitPrice"] * (1 - df["Discount"]), 2)
df["OrderDate"] = pd.to_datetime(df["OrderDate"]).dt.date

df = df.sort_values("OrderDate").reset_index(drop=True)
df.to_csv("/home/claude/sales-data-analysis/data/retail_sales.csv", index=False)
print(df.shape)
print(df.head())
