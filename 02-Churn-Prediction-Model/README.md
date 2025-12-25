# Customer Churn Prediction Model

**Goal:** Predict which telecom customers are likely to leave (churn) so the retention team can proactively intervene.

## 📌 Project Overview
Customer churn is a critical metric for subscription businesses. For this project, I used the **Telco Customer Churn** dataset to identify risk factors. By analyzing demographics, usage patterns, and contract details, I built a machine learning model that flags high-risk customers.

**My Approach:**
1.  **EDA:** I discovered that customers with month-to-month contracts and fiber optic internet were significantly more likely to churn.
2.  **Preprocessing:** Applied One-Hot Encoding and scaling to prepare features for modeling.
3.  **Modeling:** I compared Logistic Regression, Random Forest, and XGBoost. XGBoost gave the best balance of Precision and Recall.

## 📊 Key Results
*   **Churn Rate:** The dataset had an overall churn rate of ~26%.
*   **Top Predictor:** "Contract Type" was the strongest indicator of churn risk.

## 📂 Structure
*   `notebooks/`: Detailed step-by-step analysis, from EDA to Model Evaluation.
*   `models/`: Saved model artifacts.

## 🚀 How to Run
1.  Make sure `WA_Fn-UseC_-Telco-Customer-Churn.csv` is in `data/`.
2.  Open `notebooks/01_eda.ipynb` to see the initial discovery process.
