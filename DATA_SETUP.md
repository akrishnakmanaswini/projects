# Data Sources & Setup

This repository uses high-quality datasets from Kaggle to simulate real-world analytics scenarios. 

**Note for Reviewers/Collaborators:**
The raw data files are not included in this repository to keep the repo size manageable. You can download them directly from the sources below.

## 1. Sales Analytics (Project 1)
**Source:** [Sample Sales Data (Kaggle)](https://www.kaggle.com/datasets/kyanyoga/sample-sales-data)
*   **Command:** `kaggle datasets download -d kyanyoga/sample-sales-data -p ./01-Sales-Analytics-Dashboard/data/ --unzip`
*   **File Used:** `sales_data_sample.csv`

## 2. Customer Churn (Project 2)
**Source:** [Telco Customer Churn (Kaggle)](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)
*   **Command:** `kaggle datasets download -d blastchar/telco-customer-churn -p ./02-Churn-Prediction-Model/data/ --unzip`
*   **File Used:** `WA_Fn-UseC_-Telco-Customer-Churn.csv`

## 3. Time-Series Forecasting (Project 3)
**Source:** Yahoo Finance API
*   **Details:** The project uses `yfinance` to pull live stock data. No static file download is required.

## 4. Web Analytics (Project 4)
**Source:** [E-Commerce Sales Dataset (Kaggle)](https://www.kaggle.com/datasets/thedevastator/e-commerce-sales-dataset)
*   **Command:** `kaggle datasets download -d thedevastator/e-commerce-sales-dataset -p ./04-Web-Analytics-Dashboard/data/ --unzip`
*   **Details:** This dataset provides transaction-level e-commerce data for the dashboard.
