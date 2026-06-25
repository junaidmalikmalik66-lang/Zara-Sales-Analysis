# ← Task 2: pivot-style groupby
import pandas as pd
df=pd.read_excel("Zara_Sales.xlsx")
# Sales By Section
salesbygender=df.groupby("section")["Sales Volume"].sum()
print(salesbygender)
# Sales By Season
season=df.groupby("season")["Sales Volume"].sum().sort_values(ascending=False)
print(season)
# Sales By Position 
SalesByPosition=df.groupby('Product Position')["Sales Volume"].sum()
print(SalesByPosition)
# Sales By Material
avg_pri_mat=df.groupby("material")["price"].mean().round(2)
sort=avg_pri_mat.sort_values(ascending=True)
print(sort)