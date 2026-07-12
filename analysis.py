"""
Retail Sales Data Analysis
Author: Thammisetti Mohan

Analyzes 2 years of synthetic retail sales data to surface revenue trends,
regional performance, category performance, and discount impact.
Outputs summary stats to console and saves charts to /outputs.
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

DATA_PATH = "data/retail_sales.csv"
OUT_DIR = "outputs"
os.makedirs(OUT_DIR, exist_ok=True)

df = pd.read_csv(DATA_PATH, parse_dates=["OrderDate"])
df["Month"] = df["OrderDate"].dt.to_period("M").astype(str)

# ---------- 1. Overall KPIs ----------
total_revenue = df["Revenue"].sum()
total_orders = len(df)
avg_order_value = df["Revenue"].mean()

print("=== KPI Summary ===")
print(f"Total Revenue: ${total_revenue:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Average Order Value: ${avg_order_value:,.2f}")
print()

# ---------- 2. Monthly revenue trend ----------
monthly = df.groupby("Month")["Revenue"].sum().reset_index()
plt.figure(figsize=(10, 5))
plt.plot(monthly["Month"], monthly["Revenue"], marker="o", color="#1F3864")
plt.xticks(rotation=45, ha="right")
plt.title("Monthly Revenue Trend (2024-2025)")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/monthly_revenue_trend.png", dpi=150)
plt.close()

# ---------- 3. Revenue by region ----------
region_rev = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
plt.figure(figsize=(7, 5))
region_rev.plot(kind="bar", color="#2E5C9A")
plt.title("Total Revenue by Region")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/revenue_by_region.png", dpi=150)
plt.close()

# ---------- 4. Revenue by category ----------
cat_rev = df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)
plt.figure(figsize=(7, 5))
cat_rev.plot(kind="barh", color="#4472C4")
plt.title("Total Revenue by Product Category")
plt.xlabel("Revenue ($)")
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/revenue_by_category.png", dpi=150)
plt.close()

# ---------- 5. Discount impact on revenue ----------
disc_impact = df.groupby("Discount")["Revenue"].mean()
plt.figure(figsize=(7, 5))
disc_impact.plot(kind="bar", color="#8FAADC")
plt.title("Average Order Revenue by Discount Level")
plt.ylabel("Avg Revenue ($)")
plt.xlabel("Discount Rate")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/discount_impact.png", dpi=150)
plt.close()

# ---------- 6. Channel split ----------
channel_rev = df.groupby("Channel")["Revenue"].sum()
plt.figure(figsize=(5, 5))
plt.pie(channel_rev, labels=channel_rev.index, autopct="%1.1f%%",
        colors=["#1F3864", "#8FAADC"])
plt.title("Revenue Share: Online vs In-Store")
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/channel_split.png", dpi=150)
plt.close()

print("=== Revenue by Region ===")
print(region_rev)
print()
print("=== Revenue by Category ===")
print(cat_rev)
print()
print("Charts saved to /outputs")
