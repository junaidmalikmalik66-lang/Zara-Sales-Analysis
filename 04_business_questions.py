#  ← Task 4: revenue col, comparisons
import pandas as pd
df=pd.read_excel("Zara_Sales.xlsx")
df.info()
df["Revenue"]=df["Sales Volume"] * df["price"]
update=df.to_excel("Zara_Sales.xlsx",index=False)
# 1.	Does promotion increase sales?
# o	Compare average sales (Promotion Yes vs No)

promo=df.groupby("Promotion")["Sales Volume"].mean().round(2)
print(promo)

# 2.	Which season generates highest sales?
season=df.groupby("season")["Sales Volume"].sum().idxmax()
print("Best Season:",season)
# 3.	Which material sells the most?
material=df.groupby("material")["Sales Volume"].sum().idxmax()
print("Highest Sales Material :",material)
# 4.	Which country (origin) produces highest sales?
origin=df.groupby("origin")["Sales Volume"].sum().idxmax()
print("Best Origin:",origin)

#  5.	Which section (MAN/WOMAN) has higher revenue?
Revenue_comp=df.groupby("section")["Revenue"].sum()
print("\n Revenue Comparsion:")
print(Revenue_comp)

# Answers:
# Q1: Yes
# Q2: Autumn
# Q3: Cotton
# Q4: China
# Q5: Women