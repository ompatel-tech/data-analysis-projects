# ==========================================
# COVID-19 DATA ANALYSIS PROJECT
# Author: Om Patel
# Tools: Pandas, NumPy, Matplotlib
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

plt.style.use("ggplot")

# ==========================================
# 1. Load Dataset
# ==========================================

df = pd.read_csv("covid_data.csv")

df.columns = df.columns.str.strip()

# ==========================================
# 2. Data Cleaning
# ==========================================

df["date"] = pd.to_datetime(df["date"], errors="coerce")

df = df[[
    "location",
    "date",
    "total_cases",
    "new_cases",
    "total_deaths",
    "new_deaths"
]]

df.dropna(inplace=True)

# ==========================================
# 3. Create Images Folder
# ==========================================

if not os.path.exists("images"):
    os.makedirs("images")

# ==========================================
# 4. Country-wise Analysis (Example: India)
# ==========================================

india = df[df["location"] == "India"]

# ==========================================
# 5. KPI Summary
# ==========================================

latest_data = india.sort_values("date").iloc[-1]

print("\n========== INDIA COVID SUMMARY ==========")
print(f"Total Cases  : {latest_data['total_cases']:,}")
print(f"Total Deaths : {latest_data['total_deaths']:,}")
print("=========================================\n")

# ==========================================
# 6. Total Cases Over Time
# ==========================================

plt.figure(figsize=(10,5))
plt.plot(india["date"], india["total_cases"])
plt.title("Total COVID Cases in India Over Time")
plt.xlabel("Date")
plt.ylabel("Total Cases")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/india_total_cases.png")
plt.show()

# ==========================================
# 7. New Cases Trend
# ==========================================

plt.figure(figsize=(10,5))
plt.plot(india["date"], india["new_cases"])
plt.title("Daily New COVID Cases in India")
plt.xlabel("Date")
plt.ylabel("New Cases")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/india_new_cases.png")
plt.show()

# ==========================================
# 8. Death Rate Calculation
# ==========================================

india["death_rate"] = india["total_deaths"] / india["total_cases"]

plt.figure(figsize=(10,5))
plt.plot(india["date"], india["death_rate"])
plt.title("COVID Death Rate in India")
plt.xlabel("Date")
plt.ylabel("Death Rate")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/india_death_rate.png")
plt.show()

print("✅ COVID Analysis Completed Successfully!")