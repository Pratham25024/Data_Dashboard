# dashboard.py

import pandas as pd
import matplotlib.pyplot as plt

# 1. Load Data
df = pd.read_csv("Datasets.csv", parse_dates=["Date"])
print("✅ Data Loaded Successfully!\n")
print(df.head())

# 2. Summary Stats
print("\n📊 Summary Statistics:")
print(df.describe())

# 3. Sales Trend Over Time
plt.figure(figsize=(8,5))
df.groupby("Date")["Sales"].sum().plot(marker="o")
plt.title("Sales Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.grid()
plt.show()

# 4. Sales by Product
plt.figure(figsize=(6,4))
df.groupby("Product")["Sales"].sum().plot(kind="bar", color="skyblue")
plt.title("Total Sales by Product")
plt.ylabel("Sales")
plt.show()

# 5. Sales by Region
plt.figure(figsize=(6,4))
df.groupby("Region")["Sales"].sum().plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales Share by Region")
plt.ylabel("")  # remove ylabel
plt.show()

# 6. Top 5 Days
top_days = df.groupby("Date")["Sales"].sum().nlargest(5)
print("\n🏆 Top 5 Sales Days:")
print(top_days)
