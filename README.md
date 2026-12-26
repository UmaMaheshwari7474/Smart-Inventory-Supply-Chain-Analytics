# Smart Inventory & Supply Chain Analytics

An end-to-end Data Analytics project that analyzes inventory levels, sales performance, warehouse stock, and supplier delivery performance using Python, SQL, Excel, Power Query, and Power BI.

## Project Overview

This project focuses on transforming raw operational data into meaningful business insights. It helps identify low-stock products, monitor sales trends, analyze supplier delivery performance, and generate automated MIS reports.

**Note:** This project uses simulated datasets for educational and portfolio purposes. It does not use real defence or military data.

## Technologies Used

- **Excel:** Data cleaning and validation
- **Power Query:** Data transformation
- **PostgreSQL:** Data storage and SQL analysis
- **Python:** Data processing and automation
- **Pandas & NumPy:** Data analysis
- **Matplotlib & Seaborn:** Data visualization
- **Power BI:** Interactive dashboards
- **Git & GitHub:** Version control

## Project Workflow

1. Generated raw datasets for products, sales, inventory, and suppliers.
2. Cleaned missing values, duplicates, and invalid stock records using Excel.
3. Applied transformations using Power Query.
4. Stored and queried datasets using PostgreSQL.
5. Performed SQL analysis using JOINs, aggregations, subqueries, CTEs, and window functions.
6. Analyzed datasets using Python, Pandas, and NumPy.
7. Performed statistical analysis and identified business insights.
8. Developed an interactive Power BI dashboard.
9. Automated monthly MIS reporting using Python and Excel.

## Dataset Details

| Dataset | Description |
|---|---|
| Products | Product details, categories, and prices |
| Sales | Order dates, quantities, and revenue |
| Inventory | Warehouse stock and reorder levels |
| Suppliers | Supplier details and delivery status |

The datasets contain simulated operational records.

## Power BI Dashboard

The dashboard contains four analytical pages:
## Dashboard Previews

### Executive Overview
![Executive Overview](reports/executive_overview.png)

### Inventory Analysis
![Inventory Analysis](reports/inventory_analysis.png)

### Sales Analysis
![Sales Analysis](reports/sales_analysis.png)

### Supplier Performance
![Supplier Performance](reports/supplier_performance.png)

### 1. Executive Overview
- Total Revenue
- Total Orders
- Total Products
- Total Quantity Sold
- Total Stock
- On-Time Delivery Percentage
- Monthly Revenue Trend
- Revenue by Category
- Top 5 Products by Revenue

### 2. Inventory Analysis
- Total Stock
- Low Stock Records
- Stock by Warehouse
- Products Requiring Reorder
- Stock by Category

### 3. Sales Analysis
- Total Revenue
- Total Orders
- Total Quantity Sold
- Revenue by Category
- Top 10 Products by Quantity Sold
- Monthly Sales Quantity Trend

### 4. Supplier Performance
- Total Deliveries
- On-Time Deliveries
- On-Time Delivery Percentage
- Total Suppliers
- Delivery Status Distribution
- Supplier-wise Deliveries
- Supplier Delivery Details

## Key Business Insights

Based on the generated dataset:

| KPI | Result |
|---|---:|
| Total Revenue | 12,322,874 |
| Total Orders | 999 |
| Total Products | 50 |
| Available Stock | 13,489 |
| Low Stock Records | 7 |
| Total Suppliers | 50 |
| On-Time Deliveries | 35 |
| On-Time Delivery Rate | 70% |

### Observations

- Identified 7 inventory records requiring stock attention.
- Observed a 70% on-time supplier delivery rate.
- Analyzed monthly revenue trends and category-wise sales performance.
- Identified top-performing products based on revenue.
- Generated an automated Excel MIS report containing executive KPIs and detailed analysis.

## Automated MIS Reporting

A Python script generates an Excel workbook containing:

- Executive Summary
- Category Revenue
- Monthly Revenue
- Top Products
- Inventory Report
- Supplier Report

Output: `reports/Monthly_MIS_Report.xlsx`

## Project Structure

```text
Data_Analyst_Project/
├── datasets/
│   ├── raw/
│   └── cleaned/
├── excel/
├── sql/
├── python/
│   ├── generate_data.py
│   ├── data_analysis.py
│   ├── statistics_analysis.py
│   └── mis_report.py
├── powerbi/
│   └── Smart_Inventory_Analytics.pbix
├── reports/
│   └── Monthly_MIS_Report.xlsx
├── .gitignore
└── README.md
```

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/UmaMaheshwari7474/Smart-Inventory-Supply-Chain-Analytics.git
```

2. Navigate to the project directory:

```bash
cd Smart-Inventory-Supply-Chain-Analytics
```

3. Install the required Python packages:

```bash
pip install pandas numpy matplotlib seaborn openpyxl
```

4. Generate datasets:

```bash
python python/generate_data.py
```

5. Run data analysis:

```bash
python python/data_analysis.py
```

6. Run statistical analysis:

```bash
python python/statistics_analysis.py
```

7. Generate the monthly MIS report:

```bash
python python/mis_report.py
```

Open the `.pbix` file using Power BI Desktop to explore the interactive dashboard.

## Skills Demonstrated

- Data Cleaning and Validation
- Exploratory Data Analysis (EDA)
- SQL Querying and Database Management
- Statistical Analysis
- Data Visualization
- Dashboard Development
- Business Intelligence
- MIS Reporting and Automation
- Analytical Problem Solving

## Author

**Uma Maheshwari**

B.Tech – Computer Science and Engineering (Artificial Intelligence)

GitHub: [UmaMaheshwari7474](https://github.com/UmaMaheshwari7474)