
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 1. Load datasets
products = pd.read_csv("datasets/raw/products.csv")
sales = pd.read_csv("datasets/raw/sales.csv")
inventory = pd.read_csv("datasets/raw/inventory.csv")
suppliers = pd.read_csv("datasets/raw/suppliers.csv")

print("All datasets loaded successfully!")

# 2. Explore datasets
print("\nPRODUCTS INFO")
print(products.info())

print("\nSALES SUMMARY")
print(sales.describe())

# 3. Clean Products
products["Category"] = products["Category"].fillna("Unknown")
products = products.drop_duplicates(subset="Product_ID")

# 4. Clean Sales
sales = sales.drop_duplicates(subset="Order_ID")
sales["Order_Date"] = pd.to_datetime(sales["Order_Date"])

# Missing quantity records are excluded from sales analysis
sales = sales.dropna(subset=["Quantity"])
sales["Quantity"] = sales["Quantity"].astype(int)

# 5. Clean Inventory
inventory["Data_Issue"] = np.where(
    inventory["Stock_Quantity"] < 0,
    "Invalid Stock",
    "Valid"
)

# Keep invalid records flagged, but exclude them from stock KPIs
valid_inventory = inventory[
    inventory["Stock_Quantity"] >= 0
].copy()

# 6. Clean Suppliers
suppliers["Delivery_Date"] = pd.to_datetime(
    suppliers["Delivery_Date"]
)

# 7. Merge Sales and Products
sales_analysis = pd.merge(
    sales,
    products,
    on="Product_ID",
    how="left"
)

# 8. Business Analysis
total_revenue = sales_analysis["Revenue"].sum()
total_orders = sales_analysis["Order_ID"].nunique()
total_products = products["Product_ID"].nunique()

print("\nBUSINESS SUMMARY")
print("Total Revenue:", total_revenue)
print("Total Orders:", total_orders)
print("Total Products:", total_products)

# 9. Category-wise Revenue
category_revenue = sales_analysis.groupby(
    "Category"
)["Revenue"].sum().sort_values(ascending=False)

print("\nCATEGORY-WISE REVENUE")
print(category_revenue)

# 10. Top 5 Products
top_products = sales_analysis.groupby(
    "Product_Name"
)["Revenue"].sum().sort_values(ascending=False).head(5)

print("\nTOP 5 PRODUCTS")
print(top_products)

# 11. Monthly Revenue
sales_analysis["Month"] = (
    sales_analysis["Order_Date"].dt.to_period("M").astype(str)
)

monthly_revenue = sales_analysis.groupby(
    "Month"
)["Revenue"].sum()

print("\nMONTHLY REVENUE")
print(monthly_revenue)

# 12. Inventory Analysis
low_stock = valid_inventory[
    valid_inventory["Stock_Quantity"] <
    valid_inventory["Reorder_Level"]
]

print("\nLOW STOCK PRODUCTS")
print(low_stock)

# 13. Supplier Analysis
supplier_performance = suppliers.groupby(
    "Delivery_Status"
).size()

print("\nSUPPLIER PERFORMANCE")
print(supplier_performance)

# 14. Save cleaned datasets
os.makedirs("datasets/cleaned", exist_ok=True)

products.to_csv(
    "datasets/cleaned/products_final.csv", index=False
)
sales_analysis.to_csv(
    "datasets/cleaned/sales_final.csv", index=False
)
valid_inventory.to_csv(
    "datasets/cleaned/inventory_final.csv", index=False
)
suppliers.to_csv(
    "datasets/cleaned/suppliers_final.csv", index=False
)

# 15. Visualize category revenue
plt.figure(figsize=(9, 5))
category_revenue.plot(kind="bar")
plt.title("Category-wise Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("reports/category_revenue.png")
plt.show()

# 16. Monthly Revenue Chart
plt.figure(figsize=(10, 5))
monthly_revenue.plot(kind="line", marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("reports/monthly_revenue.png")
plt.show()

print("\nDATA ANALYSIS COMPLETED SUCCESSFULLY!")
