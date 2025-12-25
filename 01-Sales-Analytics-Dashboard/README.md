# Sales Analytics Dashboard

**Goal:** Transform raw sales transaction data into actionable insights to help sales teams identify high-value regions.

## 📌 Project Overview
In this project, I simulated a real-world scenario where a sales director needs a clear view of performance metrics. Instead of relying on manual Excel reports, I built an automated pipeline that cleans the data and feeds it into an interactive dashboard.

**Key Questions Answered:**
*   Which regions are driving the most profit?
*   How do sales trends vary by category?
*   Who are our top-performing customers?

## 🔧 implementation Details
*   **Data Cleaning (Python):** I used Pandas to standardize date formats, handle null values, and merge customer reference tables.
*   **Database Design (SQL):** Modeled the cleaned data into a star schema (FactSales, DimCustomer, DimProduct) to optimize query performance.
*   **Analysis:** Performed statistical tests to check if discounts actually lead to higher overall profit (Spoiler: They don't always!).

## 📂 Structure
*   `notebooks/`: Python scripts for ETL and initial EDA.
*   `sql_scripts/`: The schema definitions and business queries.
*   `dashboard/`: The Power BI file (`.pbix`).

## 🚀 How to Run
1.  Ensure you have the `sales_data_sample.csv` in the `data/` folder (see [Setup Guide](../DATA_SETUP.md)).
2.  Run the ETL notebook: `jupyter notebook notebooks/01_data_cleaning.ipynb`.
3.  (Optional) Execute the SQL scripts if you have a local Postgres/MySQL instance.
