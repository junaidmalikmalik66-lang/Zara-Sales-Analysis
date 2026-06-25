#  ← Task 7: correlation, combos
import pandas as pd
df=pd.read_excel("Zara_Sales.xlsx")
# print(df.info())
# 1.	Correlation between Price and Sales Volume
# o	Does higher price reduce sales?

corelation=df["price"].corr(df["Sales Volume"]).round(2)
print(corelation)

# 2.	Best combination:
# o	Section + Season (which combo sells most?)

comb=df.groupby(["section","season"])["Sales Volume"].sum().head(5).sort_values(ascending=False).reset_index()
print(comb)

# 3.	Most profitable material

Profitable=df.groupby(["material"])["revenue"].sum().idxmax()
print("Best Profitable:",Profitable)

# 4.	Which product position gives best revenue?
best_position=df.groupby("Product Position")["Revenue"].sum().idxmax()
print("Best Position:",best_position)