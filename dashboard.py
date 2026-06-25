# Task 8 — Dashboard Summary
# A single script that prints key KPIs and shows 3 charts together

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("Zara_Sales.xlsx")

# Creating Dashboard

print("===== ZARA SALES DASHBOARD =====")
print(f"Total Revenue:  ${df['Revenue'].sum():,.2f}")
print(f"Total Sales:    {df['Sales Volume'].sum():,}")
print(f"Best Season:    {df.groupby('season')['Revenue'].sum().idxmax()}")
print(f"Best Section:   {df.groupby('section')['Revenue'].sum().idxmax()}")
print(f"Top Product:    {df.loc[df['Revenue'].idxmax(), 'name']}")

# ── 3 Charts in one window 
fig, axes = plt.subplots(1, 3, figsize=(15, 5))
fig.suptitle("Zara Sales Dashboard", fontsize=16)

# Chart 1 - Sales by Section
df.groupby("section")["Revenue"].sum().plot(kind="bar", ax=axes[0], color=["steelblue","salmon"])
axes[0].set_title("Revenue by Section")

# Chart 2 - Sales by Season
df.groupby("season")["Revenue"].sum().plot(kind="pie", ax=axes[1], autopct="%1.1f%%")
axes[1].set_title("Revenue by Season")

# Chart 3 - Top 10 Products by Revenue
df.groupby("name")["Revenue"].sum().nlargest(10).sort_values(ascending=True).plot(kind="barh", ax=axes[2], color="#d0b910",width=0.7)
axes[2].set_title("Top 10 Products")

plt.tight_layout()
plt.show()