# ← Task 5: bar, pie, histogram
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_excel("Zara_Sales.xlsx")
fig, axes = plt.subplots(1, 2, figsize=(10, 5))
fig.suptitle("Zara Sales Dashboard", fontsize=16)

# Chart 1 - Sales by Section
df.groupby("section")["Revenue"].sum().plot(kind="bar", ax=axes[0], color=["steelblue","salmon"])
axes[0].set_title("Revenue by Section")

# Chart 2 - Sales by Season
df.groupby("season")["Revenue"].sum().plot(kind="pie", ax=axes[1], autopct="%1.1f%%")
axes[1].set_title("Revenue by Season")

plt.tight_layout()
plt.show()

# Chart 3 -Sales by origin
origin=df.groupby("origin")["Sales Volume"].sum().sort_values(ascending=False)
font1={'family':'serif','color':"#f51212",'size':'15'}
origin.plot(kind="bar", color="#d0b910",width=0.7)
plt.title("Sales By Origin",fontsize=20,color="#120af3",family='serif')
plt.xlabel("Origins",font1)
plt.xticks(rotation=40)
plt.ylabel("Sales Volume",font1)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()
# Chart 4 Price by Distribution

df["price"].plot(kind="hist", bins=10, color="steelblue", edgecolor="black")

plt.title("Price Distribution of Zara Products")
plt.xlabel("Price")
plt.ylabel("Number of Products")
plt.show()

