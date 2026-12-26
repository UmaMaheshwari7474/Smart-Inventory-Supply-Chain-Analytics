
import pandas as pd
import numpy as np

# Load analysed datasets
sales = pd.read_csv("datasets/cleaned/sales_final.csv")
inventory = pd.read_csv("datasets/cleaned/inventory_final.csv")
products = pd.read_csv("datasets/cleaned/products_final.csv")
suppliers = pd.read_csv("datasets/cleaned/suppliers_final.csv")

# 1. Revenue Statistics
print("\n--- REVENUE STATISTICS ---")

print("Mean Revenue:", sales["Revenue"].mean())
print("Median Revenue:", sales["Revenue"].median())
print("Minimum Revenue:", sales["Revenue"].min())
print("Maximum Revenue:", sales["Revenue"].max())
print("Standard Deviation:", sales["Revenue"].std())

# 2. Category Performance
print("\n--- CATEGORY PERFORMANCE ---")

category_analysis = sales.groupby("Category").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Quantity=("Quantity", "sum"),
    Total_Orders=("Order_ID", "nunique")
).sort_values("Total_Revenue", ascending=False)

print(category_analysis)

# 3. Inventory Statistics
print("\n--- INVENTORY STATISTICS ---")

print("Total Available Stock:",
      inventory["Stock_Quantity"].sum())

low_stock = inventory[
    inventory["Stock_Quantity"] < inventory["Reorder_Level"]
]

print("Low Stock Records:", len(low_stock))

# 4. Supplier Performance
print("\n--- SUPPLIER PERFORMANCE ---")

on_time = (suppliers["Delivery_Status"] == "On Time").sum()
total = len(suppliers)

on_time_percentage = (on_time / total) * 100

print("Total Deliveries:", total)
print("On Time Deliveries:", on_time)
print("On Time Percentage:", round(on_time_percentage, 2), "%")

# 5. Correlation Analysis
print("\n--- CORRELATION ---")

correlation = sales[["Quantity", "Revenue"]].corr()

print(correlation)

# 6. Monthly Performance
print("\n--- MONTHLY PERFORMANCE ---")

sales["Order_Date"] = pd.to_datetime(sales["Order_Date"])

monthly = sales.groupby(
    sales["Order_Date"].dt.to_period("M")
)["Revenue"].sum()

print(monthly)

# 7. Generate Business Insights
print("\n--- BUSINESS INSIGHTS ---")

best_category = category_analysis["Total_Revenue"].idxmax()

print("Highest Revenue Category:", best_category)

if len(low_stock) > 0:
    print("Action: Review low-stock products for replenishment.")
else:
    print("Action: No products currently below reorder level.")

print("Action: Monitor supplier delivery performance.")
print("Action: Review monthly revenue trends for planning.")

print("\nSTATISTICAL ANALYSIS COMPLETED!")
