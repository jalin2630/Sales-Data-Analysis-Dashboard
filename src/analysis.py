import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/sales_data.csv")

df["Revenue"] = df["Quantity"] * df["Price"]

print(df)

total_revenue = df["Revenue"].sum()

print("\nTotal Revenue =", total_revenue)

product_sales = df.groupby("Product")["Revenue"].sum()

print("\nRevenue by Product:")
print(product_sales)

product_sales.plot(kind="bar")

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")

plt.savefig("charts/revenue_chart.png")

top_product = product_sales.idxmax()
top_revenue = product_sales.max()

print("\nTop Product:", top_product)
print("Revenue:", top_revenue)
quantity_sales = df.groupby("Product")["Quantity"].sum()

print("\nQuantity Sold:")
print(quantity_sales)

plt.show()