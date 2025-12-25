# Model Card: Customer Churn Predictor

## Model Overview
- **Objective:** Predict if a customer will churn in the next month.
- **Algorithm:** XGBoost Classifier
- **Input:** Customer demographics, service usage, billing info.
- **Output:** Probability of churn (0-1).

## Performance
- **Accuracy:** 86.8%
- **ROC-AUC:** 0.934
- **Precision:** 75.2%
- **Recall:** 71.3%

## Limitations
- Model trained on data from 2023; may need retraining for new market conditions.
- Bias towards 'Month-to-month' contract customers due to higher prevalence in training data.
