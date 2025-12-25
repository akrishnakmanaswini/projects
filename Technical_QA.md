# Technical Q&A

This document contains technical notes and key decisions made during the development of these projects. It serves as a reference for the architectural and analytical choices I made.

## 1. SQL (Sales Analytics)
**Q: Why use a Star Schema?**
A: De-normalizing the transaction data into Fact and Dimension tables (Customers, Products) significantly improves query performance for aggregations, which is critical for the Power BI dashboard refresh rate.

**Q: Handling Nulls in Regional Data?**
A: I chose to flag missing regional data as 'Unknown' rather than dropping rows to preserve total revenue metrics, ensuring financial accuracy over geographical precision.

## 2. Machine Learning (Churn Prediction)
**Q: Addressing Class Imbalance?**
A: The churn dataset was imbalanced (74:26). I experimented with SMOTE upsampling but found that tuning the `scale_pos_weight` parameter in XGBoost yielded better precision without introducing synthetic noise.

**Q: Feature Importance?**
A: `Contract_Type` and `Internet_Service` were the dominant predictors. This aligns with domain knowledge—flexible contracts allow easier exit.

## 3. Forecasting (Time-Series)
**Q: ARIMA vs Prophet?**
A: ARIMA performed well on short-term trends but struggled with holiday effects. Facebook Prophet was chosen for the final model because of its built-in holiday regressors and robustness to missing daily data points.

## 4. Web Dashboard (Architecture)
**Q: Why Streamlit?**
A: Speed to market. Streamlit allowed me to turn Python data scripts into a fully interactive web app in hours, not days.
**Q: Performance Optimization?**
A: I implemented `@st.cache_data` to store the loaded dataframe in memory, preventing expensive CSV reloads on every user interaction.
