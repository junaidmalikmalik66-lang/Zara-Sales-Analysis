# Task 1: totals, avg, min/max
import pandas as pd
df=pd.read_excel("Zara_Sales.xlsx")
print(df.info())
Total_pro=df["Product ID"].notnull().sum()
print(f"Total Products: {Total_pro}")
Total_sal=df["Sales Volume"].sum()
print(f"Total Sales Volume: {Total_sal}")
avg_pri=(df["price"].mean()).round(2)
print(f"Average Price:{avg_pri} $")
max_pri=df["price"].max()
print(f"Max Price:{max_pri} $")
min_pri=df["price"].min()
print(f"MinPrice:{min_pri} $")