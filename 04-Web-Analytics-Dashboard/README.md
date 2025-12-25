# E-Commerce Web Analytics Dashboard

**Goal:** Create a self-service tool for stakeholders to explore sales data without needing SQL or Python knowledge.

## 📌 Project Overview
Dashboards are the final mile of data analytics. I built this interactive web application using **Streamlit** to give business users the power to slice and dice their data.

Instead of a static PDF report, this app allows users to:
*   Filter sales by Country or Category.
*   See immediate updates to KPIs (Revenue, Profit, Orders).
*   Visualize trends dynamically.

## 🔧 Tech Stack
*   **Streamlit:** For rapid UI development.
*   **Pandas:** For in-memory data manipulation.
*   **Plotly:** For interactive, zoomable charts.

## 🚀 Live Demo (Local)
1.  Ensure you have the `ecommerce_data.csv` (or similar) in the `data/` folder.
2.  Run the app:
    ```bash
    streamlit run app.py
    ```
3.  The dashboard will open in your browser at `http://localhost:8501`.
