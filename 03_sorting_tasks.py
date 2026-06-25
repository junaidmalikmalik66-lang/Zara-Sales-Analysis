#  Task 3: top 10s, promotion compare
import pandas as pd
df=pd.read_excel("Zara_Sales.xlsx")
# •	Top 10 highest sales products
top_10 = (
    df.sort_values(by="Sales Volume",ascending=False)
      .head(10).reset_index()
      
)
print(top_10)
# •	Top 10 most expensive products
top_10_exp = (
     df.sort_values(by="price", ascending=False)
    .head(10).reset_index()
    
)
print(top_10_exp)

# •	Products with Promotion = Yes vs No (compare sales)
promo_compare = (
    df.groupby("Promotion")["Sales Volume"]
      .agg(["sum", "mean", "count"])
      .sort_values("sum", ascending=False)
      .reset_index()
)

print(promo_compare)