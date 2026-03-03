# ==========================================
# SALES DATA ANALYSIS PROJECT
# Author: Om Patel
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

plt.style.use("ggplot")

# ==========================================
# 1. Load Dataset
# ==========================================

df = pd.read_csv("Sample_Superstore.csv")

# Clean column names
df.columns = df.columns.str.strip()

# ==========================================
# 2. Data Cleaning
# ==========================================

# Convert date columns
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True, errors="coerce")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], dayfirst=True, errors="coerce")

# Drop missing values if any
df.dropna(inplace=True)

# ==========================================
# 3. Create Images Folder
# ==========================================

if not os.path.exists("images"):
    os.makedirs("images")

# ==========================================
# 4. KPI Calculations
# ==========================================

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
total_quantity = df["Quantity"].sum()

df["Profit Margin"] = df["Profit"] / df["Sales"]
avg_margin = df["Profit Margin"].mean()

print("\n========== BUSINESS SUMMARY ==========")
print(f"Total Revenue      : {total_sales:,.2f}")
print(f"Total Profit       : {total_profit:,.2f}")
print(f"Total Orders       : {total_orders}")
print(f"Total Customers    : {total_customers}")
print(f"Total Quantity Sold: {total_quantity}")
print(f"Avg Profit Margin  : {avg_margin:.2%}")
print("======================================\n")

# ==========================================
# 5. Monthly Sales Trend (Year-Month Wise)
# ==========================================

df["YearMonth"] = df["Order Date"].dt.to_period("M")
monthly_sales = df.groupby("YearMonth")["Sales"].sum()

plt.figure(figsize=(10, 5))
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Year-Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/monthly_sales.png")
plt.show()

# ==========================================
# 6. Top 10 Best-Selling Products
# ==========================================

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 5))
top_products.plot(kind="bar")
plt.title("Top 10 Best-Selling Products")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/top_products.png")
plt.show()

# ==========================================
# 7. Sales by Region
# ==========================================

region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(6, 4))
region_sales.plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("images/region_sales.png")
plt.show()

# ==========================================
# 8. Profit by Region
# ==========================================

region_profit = df.groupby("Region")["Profit"].sum()

plt.figure(figsize=(6, 4))
region_profit.plot(kind="bar")
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("images/region_profit.png")
plt.show()

# ==========================================
# 9. Sales by Category
# ==========================================

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(6, 4))
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("images/category_sales.png")
plt.show()

print("✅ Analysis Completed Successfully!")