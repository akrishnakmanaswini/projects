# Time-Series Forecasting

**Goal:** Forecast future stock prices to aid in investment decision-making.

## 📌 Project Overview
Financial markets are notoriously difficult to predict. In this project, I wanted to explore how well classical statistical methods (ARIMA) compare against modern tools (Facebook Prophet) when forecasting stock trends.

I used **Python and yfinance** to pull real-time historical data for major tech stocks (like AAPL) and applied time-series decomposition to understand seasonality and underlying trends.

## 🔧 Implementation details
*   **Data Source:** Live data via Yahoo Finance API (no static CSVs needed!).
*   **ARIMA:** Parameter tuning (p,d,q) based on autocorrelation plots.
*   **Prophet:** Excellent at handling holiday effects and robust to missing data points.

## 📂 Structure
*   `notebooks/01_data_exploration.ipynb`: Fetching data and visualizing rolling averages.
*   `notebooks/02_arima_modeling.ipynb`: Building the statistical model.
*   `notebooks/03_prophet_modeling.ipynb`: Forecasting with Prophet.

## 🚀 How to Run
1.  Install requirements: `pip install -r requirements.txt`.
2.  Run the notebooks in order. No manual data download is required for this one!
