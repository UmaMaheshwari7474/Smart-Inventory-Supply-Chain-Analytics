
import pandas as pd
import numpy as np
import os

np.random.seed(42)

# Create output folder
os.makedirs("datasets/raw", exist_ok=True)

# 1. PRODUCTS DATA
products = pd.DataFrame({
    "Product_ID": range(101, 151),
    "Product_Name": [f"Product_{i}" for i in range(1, 51)],
    "Category": np.random.choice(
        ["Electronics", "Furniture", "Clothing", "Stationery"],
        50
    ),
    "Unit_Price": np.random.randint(100, 5000, 50)
})

# 2. SALES DATA
n = 1000

sales = pd.DataFrame({
    "Order_ID": range(1001, 1001 + n),
    "Product_ID": np.random.choice(products["Product_ID"], n),
    "Order_Date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2026-01-01", "2026-12-01"),
            n
        )
    ),
    "Quantity": np.random.randint(1, 10, n)
})

sales = sales.merge(
    products[["Product_ID", "Unit_Price"]],
    on="Product_ID"
)

sales["Revenue"] = sales["Quantity"] * sales["Unit_Price"]
sales.drop(columns=["Unit_Price"], inplace=True)

# 3. INVENTORY DATA
inventory = pd.DataFrame({
    "Warehouse_ID": np.random.choice(
        ["WH001", "WH002", "WH003"], 50
    ),
    "Product_ID": products["Product_ID"],
    "Stock_Quantity": np.random.randint(0, 500, 50),
    "Reorder_Level": np.random.randint(30, 100, 50)
})

# 4. SUPPLIERS DATA
suppliers = pd.DataFrame({
    "Supplier_ID": range(501, 551),
    "Supplier_Name": [f"Supplier_{i}" for i in range(1, 51)],
    "Product_ID": np.random.choice(products["Product_ID"], 50),
    "Delivery_Date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2026-01-01", "2026-12-01"),
            50
        )
    ),
    "Delivery_Status": np.random.choice(
        ["On Time", "Delayed"], 50, p=[0.75, 0.25]
    )
})

# Introduce data quality issues for cleaning practice
sales.loc[10, "Quantity"] = np.nan
sales = pd.concat([sales, sales.iloc[[0]]], ignore_index=True)

products.loc[5, "Category"] = None
inventory.loc[8, "Stock_Quantity"] = -10

# Save CSV files
products.to_csv("datasets/raw/products.csv", index=False)
sales.to_csv("datasets/raw/sales.csv", index=False)
inventory.to_csv("datasets/raw/inventory.csv", index=False)
suppliers.to_csv("datasets/raw/suppliers.csv", index=False)

print("All 4 datasets generated successfully!")
print("Products:", len(products))
print("Sales:", len(sales))
print("Inventory:", len(inventory))
print("Suppliers:", len(suppliers))
