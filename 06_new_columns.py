#   ← Task 6: price category, high performer
import pandas as pd
df=pd.read_excel("Zara_Sales.xlsx")
# 1.	Revenue = Sales Volume × Price
df["Revenue"]=df["Sales Volume"] * df["price"]

# 2.	Price Category:
# o	Low (< 30)
# o	Medium (30–60)
# o	High (> 60)

df["Price Category"]=df["price"].apply(
    lambda x: "Low" if x <= 30
    else "Medium" if x <= 60
    else "High"
)
# 3.	High Performer:
avg_sales=df["Sales Volume"].mean()
df["Sales Performance"] = df["Sales Volume"].apply(
    lambda value: "High" if value > avg_sales else "Low"
)

update=df.to_excel("Zara_Sales.xlsx",index=False)