
import pandas as pd
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "datasets" / "cleaned"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

# Load cleaned datasets
sales = pd.read_csv(DATA_DIR / "sales_final.csv")
products = pd.read_csv(DATA_DIR / "products_final.csv")
inventory = pd.read_csv(DATA_DIR / "inventory_final.csv")
suppliers = pd.read_csv(DATA_DIR / "suppliers_final.csv")

# Calculate business KPIs
total_revenue = sales["Revenue"].sum()
total_orders = sales["Order_ID"].nunique()
total_products = products["Product_ID"].nunique()
total_stock = inventory["Stock_Quantity"].sum()
low_stock = (
    inventory["Stock_Quantity"] < inventory["Reorder_Level"]
).sum()

total_suppliers = suppliers["Supplier_ID"].nunique()

on_time = (
    suppliers["Delivery_Status"].astype(str).str.strip().str.lower()
    == "on time"
).sum()

on_time_percentage = (
    on_time / len(suppliers) * 100 if len(suppliers) else 0
)

# Summary report
summary = pd.DataFrame({
    "KPI": [
        "Total Revenue",
        "Total Orders",
        "Total Products",
        "Total Available Stock",
        "Low Stock Records",
        "Total Suppliers",
        "On-Time Deliveries",
        "On-Time Delivery Percentage"
    ],
    "Value": [
        total_revenue,
        total_orders,
        total_products,
        total_stock,
        low_stock,
        total_suppliers,
        on_time,
        round(on_time_percentage, 2)
    ]
})

# Revenue by category
category_report = (
    sales.groupby("Category", as_index=False)["Revenue"]
    .sum()
    .sort_values("Revenue", ascending=False)
)

# Monthly revenue
monthly_report = (
    sales.groupby("Month", as_index=False)["Revenue"]
    .sum()
)

# Top 5 products
top_products = (
    sales.groupby("Product_Name", as_index=False)["Revenue"]
    .sum()
    .sort_values("Revenue", ascending=False)
    .head(5)
)

# Inventory report
inventory_report = inventory.copy()

inventory_report["Stock_Status"] = inventory_report.apply(
    lambda row: "Low Stock"
    if row["Stock_Quantity"] < row["Reorder_Level"]
    else "Sufficient Stock",
    axis=1
)

# Supplier report
supplier_report = (
    suppliers.groupby("Delivery_Status", as_index=False)
    .size()
    .rename(columns={"size": "Delivery_Count"})
)

# Export all reports into one Excel workbook
output_file = REPORT_DIR / "Monthly_MIS_Report.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="Executive Summary", index=False)
    category_report.to_excel(writer, sheet_name="Category Revenue", index=False)
    monthly_report.to_excel(writer, sheet_name="Monthly Revenue", index=False)
    top_products.to_excel(writer, sheet_name="Top Products", index=False)
    inventory_report.to_excel(writer, sheet_name="Inventory Report", index=False)
    supplier_report.to_excel(writer, sheet_name="Supplier Report", index=False)

print("MIS Report generated successfully!")
print(f"Report location: {output_file}")
print("\nExecutive Summary:")
print(summary)
