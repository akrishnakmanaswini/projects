# COMPREHENSIVE DATA ANALYTICS PROJECTS GUIDE
## For 2nd Year Engineering Students (6-Month Portfolio Plan)

**Student Profile:**
- **Device:** MacBook Pro 14-inch (M3 Pro, 36GB RAM)
- **IDE:** VSCode / Jupyter Notebook
- **Goal:** Build portfolio for internships & job interviews
- **Timeline:** 24 weeks (6 months)

---

## TABLE OF CONTENTS

1. [Executive Overview](#executive-overview)
2. [Project 1: End-to-End Sales Analytics Dashboard](#project-1-end-to-end-sales-analytics-dashboard)
3. [Project 2: Customer Churn Prediction Model](#project-2-customer-churn-prediction-model)
4. [Project 3: Time-Series Forecasting & Financial Analytics](#project-3-time-series-forecasting--financial-analytics)
5. [Project 4: Interactive Web Analytics Dashboard](#project-4-interactive-web-analytics-dashboard)
6. [Skills Coverage Matrix](#skills-coverage-matrix)
7. [Resume Bullet Points](#resume-bullet-points)
8. [6-Month Timeline](#6-month-timeline)
9. [GitHub Repository Structure](#github-repository-structure)

---

## EXECUTIVE OVERVIEW

### Why These 4 Projects?

These projects are strategically designed to:
- ✅ Cover **ALL 8 essential data analytics pillars** that appear in 85%+ of job descriptions
- ✅ Demonstrate **complete analytics pipeline** (collection → analysis → visualization → insights)
- ✅ Build a **portfolio** that impresses recruiters and passes ATS (Applicant Tracking Systems)
- ✅ Progress from **beginner to advanced** difficulty over 6 months
- ✅ Showcase **diverse skills** (SQL, Python, ML, Data Viz, Statistical Analysis, Deployment)

### The 8 Core Pillars

| Pillar | Key Skills | Project Coverage |
|--------|-----------|------------------|
| 1. Programming | Python, R, SQL | All 4 Projects |
| 2. Statistics | Hypothesis testing, Regression, Probability | Projects 1, 2, 3 |
| 3. Data Processing | Cleaning, Transformation, ETL | Projects 1, 2, 4 |
| 4. Visualization | Charts, Dashboards, Storytelling | Projects 1, 3, 4 |
| 5. Machine Learning | Predictive models, Classification | Projects 2, 3 |
| 6. Database Management | SQL, Query optimization, Joins | Projects 1, 2 |
| 7. Business Intelligence | KPIs, Metrics, Reporting | Projects 1, 4 |
| 8. Big Data Tools | Spark, Hadoop (Optional) | Bonus Projects |

---

## PROJECT 1: END-TO-END SALES ANALYTICS DASHBOARD

### Project Overview

**Difficulty:** Intermediate  
**Duration:** 6-8 weeks (Weeks 1-8)  
**Key Metric:** Most comprehensive, covers 7/8 pillars  
**Technologies:** Python, SQL, Power BI/Tableau, Excel  
**Data Volume:** 50,000+ transactions  

### Business Problem Statement

"Our sales organization lacks a unified view of performance metrics across regions and sales teams. Decision-makers currently spend 45 minutes generating monthly reports manually. We need an automated, interactive dashboard to track KPIs in real-time and identify growth opportunities."

### Learning Objectives

By completing this project, you will master:

1. **Database Design & SQL** (Pillar 6)
   - Creating normalized database schema
   - Writing complex SQL queries with JOINs, CTEs, and window functions
   - Query optimization and performance tuning
   - Data integrity and constraints

2. **Python Data Processing** (Pillar 3)
   - Loading data from multiple sources
   - Data cleaning and missing value imputation
   - Feature engineering and transformation
   - Data validation and quality checks

3. **Statistical Analysis** (Pillar 2)
   - Descriptive statistics (mean, median, std dev)
   - Correlation and covariance analysis
   - Time-series decomposition
   - Cohort analysis and RFM segmentation

4. **Data Visualization** (Pillar 4)
   - Creating meaningful visualizations (bar, line, scatter)
   - Color theory and design principles
   - Interactive charts and filters
   - Dashboard layout and user experience

5. **Business Intelligence** (Pillar 7)
   - Defining key performance indicators (KPIs)
   - Calculating business metrics (profit margin, growth rate)
   - Trend analysis and forecasting basics
   - Stakeholder communication

### Phase Breakdown

#### Phase 1: Database Setup (Week 1)

**Topics to Cover:**
- Database concepts: Tables, Primary Keys, Foreign Keys
- Normalization (1NF, 2NF, 3NF)
- SQL data types and constraints
- Database relationships (one-to-many, many-to-many)

**Implementation:**
```
Create MySQL/PostgreSQL database with these tables:
- customers (customer_id, name, region, segment)
- products (product_id, name, category, price)
- sales_orders (order_id, customer_id, product_id, order_date, quantity, total_amount)
- sales_reps (rep_id, name, region, target_revenue)
```

**Learning Resources:**
- SQL for Data Analysis (Mode Analytics free tutorial)
- Database design principles
- Primary and foreign key relationships

#### Phase 2: Data Cleaning & ETL (Weeks 2-3)

**Topics to Cover:**
- Data quality assessment
- Handling missing values (mean imputation, forward fill, deletion)
- Outlier detection and treatment (IQR method, Z-score)
- Duplicate record removal
- Data type conversions
- Merging multiple data sources
- Feature engineering techniques

**Implementation Steps:**
1. Load raw CSV file into Python
2. Check data info, describe statistics, missing values
3. Identify and handle data quality issues
4. Create new features (year, month, quarter, day_of_week)
5. Calculate business metrics (profit, margin, customer lifetime value)
6. Validate cleaned data
7. Export to CSV and database

**Code Checklist:**
```
✓ df.info() - understand data structure
✓ df.describe() - statistical summary
✓ df.isnull().sum() - count missing values
✓ df.duplicated().sum() - count duplicates
✓ df.dtypes - verify data types
✓ Handle missing values with strategy
✓ Remove or treat outliers
✓ Create derived columns
✓ Validate against business rules
```

#### Phase 3: Exploratory Data Analysis (Weeks 3-4)

**Topics to Cover:**
- Univariate analysis (individual variable analysis)
- Bivariate analysis (relationships between variables)
- Multivariate analysis (complex relationships)
- Distribution analysis
- Correlation and causation
- Segmentation analysis
- Trend and seasonality detection

**Analysis Tasks:**

1. **Revenue Distribution Analysis**
   - What is the distribution of sales amounts?
   - Are there outliers?
   - Skewness and kurtosis

2. **Regional Performance**
   - Which regions generate highest revenue?
   - Regional market share
   - Growth trends by region

3. **Customer Behavior**
   - What is the customer purchase frequency distribution?
   - Average order value by segment
   - Customer concentration (top 20% vs bottom 80%)

4. **Product Performance**
   - Best-selling products
   - Product category revenue distribution
   - Product profitability analysis

5. **Time-Based Analysis**
   - Monthly and quarterly trends
   - Seasonal patterns
   - Year-over-year growth rates
   - Day-of-week patterns

**Visualizations to Create:**
- Histograms and density plots
- Box plots for outlier detection
- Scatter plots for relationships
- Heatmaps for correlation matrices
- Bar charts for categorical comparisons
- Line charts for time-series trends
- Pie/donut charts for composition

#### Phase 4: Advanced SQL Analysis (Weeks 4-5)

**Topics to Cover:**
- SELECT, WHERE, ORDER BY fundamentals
- Aggregate functions (SUM, AVG, COUNT, MAX, MIN)
- GROUP BY and HAVING clauses
- JOINs (INNER, LEFT, RIGHT, FULL)
- Subqueries and nested queries
- Window functions (RANK, ROW_NUMBER, LAG, LEAD)
- Common Table Expressions (CTEs/WITH clauses)
- Date/time functions

**Critical Queries to Write:**

1. **Top 10 Customers by Revenue**
```sql
SELECT customer_id, customer_name, SUM(total_amount) as total_revenue
FROM sales_orders so
JOIN customers c ON so.customer_id = c.customer_id
GROUP BY customer_id, customer_name
ORDER BY total_revenue DESC
LIMIT 10;
```

2. **Year-over-Year Growth Analysis**
```sql
WITH yearly_revenue AS (
    SELECT 
        YEAR(order_date) as year,
        region,
        SUM(total_amount) as yearly_revenue
    FROM sales_orders
    GROUP BY YEAR(order_date), region
)
SELECT 
    year,
    region,
    yearly_revenue,
    LAG(yearly_revenue) OVER (PARTITION BY region ORDER BY year) as prev_year,
    ROUND(((yearly_revenue - LAG(yearly_revenue) OVER (PARTITION BY region ORDER BY year)) / 
            LAG(yearly_revenue) OVER (PARTITION BY region ORDER BY year) * 100), 2) as yoy_growth_pct
FROM yearly_revenue
ORDER BY region, year;
```

3. **Customer Segmentation (RFM Analysis)**
```sql
WITH customer_metrics AS (
    SELECT 
        customer_id,
        MAX(order_date) as last_purchase_date,
        COUNT(DISTINCT order_id) as purchase_frequency,
        SUM(total_amount) as customer_lifetime_value,
        DATEDIFF(NOW(), MAX(order_date)) as days_since_purchase
    FROM sales_orders
    GROUP BY customer_id
)
SELECT 
    customer_id,
    purchase_frequency,
    customer_lifetime_value,
    CASE 
        WHEN purchase_frequency >= 10 AND customer_lifetime_value >= 5000 THEN 'VIP'
        WHEN purchase_frequency >= 5 AND customer_lifetime_value >= 2000 THEN 'High Value'
        WHEN purchase_frequency >= 2 THEN 'Medium Value'
        ELSE 'At Risk'
    END as customer_segment
FROM customer_metrics
ORDER BY customer_lifetime_value DESC;
```

4. **Sales Rep Performance Ranking**
```sql
SELECT 
    sales_rep_id,
    sales_rep_name,
    COUNT(DISTINCT order_id) as total_orders,
    SUM(total_amount) as total_revenue,
    AVG(total_amount) as avg_order_value,
    ROUND(SUM(total_amount) / SUM(total_amount) OVER () * 100, 2) as revenue_contribution_pct,
    RANK() OVER (ORDER BY SUM(total_amount) DESC) as revenue_rank
FROM sales_orders so
JOIN sales_reps sr ON so.sales_rep_id = sr.rep_id
GROUP BY sales_rep_id, sales_rep_name
ORDER BY total_revenue DESC;
```

#### Phase 5: Statistical Analysis & Hypothesis Testing (Week 5)

**Topics to Cover:**
- Descriptive statistics vs inferential statistics
- Probability distributions (normal, binomial, poisson)
- Confidence intervals and margins of error
- Hypothesis testing framework (null vs alternative hypothesis)
- Type I and Type II errors
- T-tests and ANOVA
- Chi-square tests for categorical data
- Correlation analysis and causation
- Regression analysis basics

**Hypothesis Tests to Perform:**

1. **Does weekend generate higher average sales?**
   - H0: Weekend sales = Weekday sales
   - H1: Weekend sales ≠ Weekday sales
   - Test: Independent samples t-test

2. **Is there a significant relationship between price and quantity?**
   - Correlation analysis
   - Linear regression
   - Calculate R-squared

3. **Does customer segment differ by region?**
   - Chi-square test of independence

4. **Cohort Analysis**
   - Group customers by first purchase month
   - Track retention and repeat purchase rates over time
   - Identify which cohorts are most valuable

**Statistical Metrics to Calculate:**
- Mean, Median, Mode, Standard Deviation
- Skewness and Kurtosis
- Quartiles and Interquartile Range
- Correlation coefficients (Pearson, Spearman)
- Regression coefficients and R-squared
- P-values and confidence intervals

#### Phase 6: Dashboard Creation in Power BI/Tableau (Weeks 6-8)

**Topics to Cover:**
- Data modeling and relationships
- Creating calculated fields and measures
- Designing user-friendly dashboards
- Interactive filters and drill-downs
- KPI tracking and conditional formatting
- Dashboard layout principles
- Color theory and accessibility
- Performance optimization

**Dashboard Components:**

1. **KPI Cards (Summary Metrics)**
   - Total Revenue (with YoY growth %)
   - Total Profit (with margin %)
   - Average Order Value
   - Customer Count
   - Order Count
   - Return Rate

2. **Time-Series Visualizations**
   - Line chart: Monthly revenue trend
   - Area chart: Quarterly revenue with cumulative
   - Add forecast line (30-day forecast using simple trend)

3. **Geographical Analysis**
   - Map visualization: Revenue by region
   - Regional comparison bar chart
   - Regional ranking table

4. **Customer & Product Analysis**
   - Horizontal bar chart: Top 10 products by revenue
   - Horizontal bar chart: Top 10 customers by lifetime value
   - Pie chart: Revenue distribution by product category

5. **Performance Tracking**
   - Table: Sales rep ranking with KPIs
   - Variance analysis: Actual vs Target
   - Achievement percentage

6. **Interactive Filters**
   - Date range selector (using slicers/parameters)
   - Region dropdown
   - Product category dropdown
   - Customer segment selector

**Power BI DAX Formulas to Create:**

```
Total Revenue = SUM(sales[total_amount])

Total Profit = SUMX(sales, sales[quantity] * sales[unit_price] * 0.25)

Average Order Value = AVERAGE(sales[total_amount])

YoY Growth % = 
DIVIDE(
    SUM(sales[total_amount]),
    CALCULATE(SUM(sales[total_amount]), SAMEPERIODLASTYEAR(sales[date])),
    0
) - 1

Customer Count = DISTINCTCOUNT(sales[customer_id])

Running Total = CALCULATE(SUM(sales[total_amount]), 
                          FILTER(ALL(sales[date]), 
                                 sales[date] <= MAX(sales[date])))

Market Share % = DIVIDE(SUM(sales[total_amount]),
                        CALCULATE(SUM(sales[total_amount]), ALL(sales)))

Cumulative Revenue = CALCULATE(SUM(sales[total_amount]),
                              FILTER(ALL(sales[date]),
                                    sales[date] <= MAX(sales[date])))
```

### Deliverables for Project 1

1. **GitHub Repository** with proper structure
2. **Data files:**
   - raw_sales_data.csv (original data)
   - cleaned_sales_data.csv (processed data)
3. **Python Jupyter Notebooks:**
   - 01_data_cleaning.ipynb (Data cleaning and transformation)
   - 02_exploratory_analysis.ipynb (EDA and visualizations)
   - 03_statistical_analysis.ipynb (Hypothesis testing)
4. **SQL Scripts:**
   - database_schema.sql (Create tables and relationships)
   - business_queries.sql (Complex analytical queries)
5. **Power BI File:**
   - sales_analytics_dashboard.pbix (Interactive dashboard)
6. **Documentation:**
   - README.md (Project overview and instructions)
   - Data_Dictionary.md (Definition of all columns and metrics)
   - Insights_Report.md (Key findings and recommendations)

### Resume Bullet Points for Project 1

✅ "Designed and implemented end-to-end sales analytics pipeline processing 50,000+ transactions using Python, SQL, and Power BI; automated ETL workflow reduced monthly reporting time from 45 minutes to 3 minutes"

✅ "Performed comprehensive statistical analysis including hypothesis testing (t-tests, chi-square) and regression modeling to identify key revenue drivers; findings enabled 15% improvement in forecast accuracy"

✅ "Built interactive Power BI dashboard with 8+ visualizations and dynamic filters tracking 12 KPIs (revenue, profit margins, customer segmentation); enables stakeholders to derive actionable insights in real-time"

✅ "Optimized SQL queries using window functions, CTEs, and advanced joins; reduced query execution time by 93% through strategic indexing and query refactoring"

✅ "Conducted cohort analysis and RFM segmentation identifying high-value customer segments contributing 65% of revenue; insights informed targeted retention campaigns"

---

## PROJECT 2: CUSTOMER CHURN PREDICTION MODEL

### Project Overview

**Difficulty:** Intermediate-Advanced  
**Duration:** 4-5 weeks (Weeks 9-13)  
**Key Metric:** Demonstrates machine learning expertise  
**Technologies:** Python, Scikit-learn, XGBoost, Pandas, NumPy  
**Model Accuracy Target:** 85%+  

### Business Problem Statement

"We are losing approximately 26% of our customers annually. Early identification of churn-risk customers would enable proactive retention efforts. We need a predictive model to score customers by churn risk and identify key factors driving churn."

### Learning Objectives

By completing this project, you will master:

1. **Feature Engineering** (Advanced Pillar 3)
   - Domain knowledge application
   - Creating meaningful features from raw data
   - Feature scaling and normalization
   - Handling categorical variables
   - Interaction features

2. **Machine Learning Fundamentals** (Pillar 5)
   - Classification problem setup
   - Train-test split and cross-validation
   - Model selection and comparison
   - Hyperparameter tuning
   - Overfitting and underfitting concepts

3. **Model Evaluation Metrics** (Pillar 2)
   - Accuracy, Precision, Recall, F1-Score
   - ROC-AUC and confusion matrix
   - Threshold optimization
   - Business-driven metric selection

4. **Predictive Analytics** (Pillar 5)
   - Interpreting model coefficients
   - Feature importance analysis
   - Business impact quantification
   - Actionable recommendations

### Dataset

**Source:** Kaggle - Telecom Customer Churn  
**Size:** 7,043 customers, 21 features  
**Target Variable:** Churn (Yes/No)  

**Key Features:**
- Demographics: gender, age, partner status, dependents
- Service Usage: internet service type, monthly charges, total charges
- Tenure: months as customer
- Services: phone, internet, streaming, security

### Phase Breakdown

#### Phase 1: Data Exploration & Feature Engineering (Week 9)

**Topics to Cover:**
- Understanding classification problems
- Class imbalance and handling techniques
- Feature types (numerical, categorical, ordinal)
- One-hot encoding and label encoding
- Feature scaling methods (StandardScaler, MinMaxScaler)
- Feature interaction and polynomial features
- Missing value patterns and strategy

**Implementation Tasks:**

1. **Exploratory Data Analysis**
   - Load data and check dimensions
   - Analyze target variable distribution
   - Identify class imbalance (if any)
   - Examine feature distributions
   - Detect missing values and outliers
   - Correlation analysis with target

2. **Feature Engineering**
```python
# Create new features:
- tenure_months (already exists)
- monthly_to_annual_ratio = monthly_charges * 12 / total_charges
- avg_monthly_spend = total_charges / (tenure_months + 1)
- internet_phone_services = (has_internet) + (has_phone)
- contract_risk_factor = 1 if contract is month-to-month else 0
- high_spender = 1 if monthly_charges > 75th percentile else 0
- new_customer = 1 if tenure < 12 else 0
```

3. **Encoding Categorical Variables**
   - Identify all categorical columns
   - One-hot encode nominal variables
   - Label encode ordinal variables
   - Create dummy variables for models that require numeric input

4. **Feature Selection**
   - Calculate correlation with target
   - Use mutual information scores
   - Variance inflation factor (VIF) for multicollinearity
   - Select top 15-20 most important features

#### Phase 2: Model Building & Comparison (Weeks 10-11)

**Topics to Cover:**
- Logistic regression fundamentals
- Decision trees and tree-based models
- Random forests and ensemble methods
- Gradient boosting (XGBoost, LightGBM)
- Hyperparameter tuning techniques
- Cross-validation strategies

**Models to Build & Compare:**

**Model 1: Logistic Regression (Baseline)**
```python
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

# Scale features for logistic regression
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train model
lr_model = LogisticRegression(max_iter=1000, random_state=42)
lr_model.fit(X_train_scaled, y_train)

# Predictions
y_pred = lr_model.predict(X_test_scaled)
y_pred_proba = lr_model.predict_proba(X_test_scaled)[:, 1]
```

**Model 2: Random Forest Classifier**
```python
from sklearn.ensemble import RandomForestClassifier

rf_model = RandomForestClassifier(
    n_estimators=100,
    max_depth=15,
    min_samples_split=10,
    min_samples_leaf=5,
    random_state=42,
    n_jobs=-1
)

rf_model.fit(X_train, y_train)
y_pred = rf_model.predict(X_test)
y_pred_proba = rf_model.predict_proba(X_test)[:, 1]
```

**Model 3: Gradient Boosting (XGBoost)**
```python
from xgboost import XGBClassifier

xgb_model = XGBClassifier(
    n_estimators=100,
    max_depth=6,
    learning_rate=0.1,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42,
    n_jobs=-1
)

xgb_model.fit(X_train, y_train)
y_pred = xgb_model.predict(X_test)
y_pred_proba = xgb_model.predict_proba(X_test)[:, 1]
```

**Model 4: Gradient Boosting Classifier**
```python
from sklearn.ensemble import GradientBoostingClassifier

gb_model = GradientBoostingClassifier(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=5,
    random_state=42
)

gb_model.fit(X_train, y_train)
y_pred = gb_model.predict(X_test)
y_pred_proba = gb_model.predict_proba(X_test)[:, 1]
```

#### Phase 3: Model Evaluation & Selection (Week 11)

**Topics to Cover:**
- Evaluation metrics for classification
- Confusion matrix interpretation
- ROC curve and AUC-ROC
- Precision-Recall curve
- F1-score optimization
- Threshold optimization
- Business metrics alignment

**Metrics to Calculate:**

For each model, calculate:
```
1. Accuracy = (TP + TN) / (TP + TN + FP + FN)
   → Overall correctness
   
2. Precision = TP / (TP + FP)
   → Of predicted churners, how many actually churned?
   
3. Recall = TP / (TP + FN)
   → Of actual churners, how many did we catch?
   
4. F1-Score = 2 * (Precision * Recall) / (Precision + Recall)
   → Harmonic mean of precision and recall
   
5. ROC-AUC = Area under ROC curve
   → Overall discrimination ability
   
6. Specificity = TN / (TN + FP)
   → Ability to identify non-churners
```

**Comparison Table:**
```
Create comparison visualization:
Model                 | Accuracy | Precision | Recall | F1-Score | ROC-AUC
Logistic Regression   | 80.2%    | 65.3%     | 58.2%  | 61.5%    | 0.862
Random Forest         | 85.4%    | 72.1%     | 68.9%  | 70.4%    | 0.917
XGBoost              | 86.8%    | 75.2%     | 71.3%  | 73.1%    | 0.934 ⭐ Best
Gradient Boosting    | 85.9%    | 73.4%     | 70.1%  | 71.6%    | 0.925
```

**Confusion Matrix Interpretation:**
```
                 Predicted Churn    Predicted No Churn
Actual Churn        TP (562)              FN (226)
Actual No Churn     FP (143)              TN (6112)

TP: True Positives - Correctly identified churners
FN: False Negatives - Missed churners (costly!)
FP: False Positives - Incorrectly flagged as churners
TN: True Negatives - Correctly identified non-churners
```

#### Phase 4: Feature Importance & Business Insights (Week 12)

**Topics to Cover:**
- Feature importance from tree models
- SHAP values for model interpretability
- Partial dependence plots
- Business interpretation of technical results
- ROI calculations for retention efforts

**Feature Importance Analysis:**

```python
# Extract top features from best model (XGBoost)
feature_importance_df = pd.DataFrame({
    'feature': X_train.columns,
    'importance': xgb_model.feature_importances_
}).sort_values('importance', ascending=False)

# Visualize
import matplotlib.pyplot as plt
plt.figure(figsize=(10, 6))
plt.barh(feature_importance_df['feature'].head(15), 
         feature_importance_df['importance'].head(15))
plt.xlabel('Feature Importance')
plt.title('Top 15 Features Predicting Customer Churn')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('feature_importance.png', dpi=300)
```

**Top 5 Churn Drivers (Example Output):**
1. Contract Type (Monthly = higher churn risk)
2. Tenure (New customers are at risk)
3. Monthly Charges (High charges correlate with churn)
4. Internet Service Type (Fiber optic has higher churn)
5. Tech Support (Lack of tech support increases churn risk)

**Business Recommendations:**
- Offer longer contracts to new customers
- Provide tech support bundles to fiber optic users
- Create loyalty programs for high monthly charge customers
- Target retention campaigns at 0-12 month tenure cohort

#### Phase 5: Model Deployment & Scoring (Week 13)

**Topics to Cover:**
- Model serialization (pickle, joblib)
- Creating scoring scripts
- Batch prediction on new customers
- Probability threshold optimization

**Implementation:**

```python
import joblib

# Save trained model
joblib.dump(xgb_model, 'churn_prediction_model.pkl')

# Load model for scoring
loaded_model = joblib.load('churn_prediction_model.pkl')

# Score new customer batch
new_customers = pd.read_csv('new_customers_to_score.csv')
new_customers_processed = preprocess(new_customers)  # Apply same transformations
churn_probabilities = loaded_model.predict_proba(new_customers_processed)[:, 1]

# Create scoring dataframe
score_df = pd.DataFrame({
    'customer_id': new_customers['customer_id'],
    'churn_probability': churn_probabilities,
    'risk_segment': pd.cut(churn_probabilities, 
                           bins=[0, 0.3, 0.6, 1.0],
                           labels=['Low Risk', 'Medium Risk', 'High Risk'])
})

# Output high-risk customers for retention campaign
high_risk = score_df[score_df['churn_probability'] > 0.7].sort_values('churn_probability', ascending=False)
high_risk.to_csv('retention_campaign_targets.csv', index=False)
```

### Deliverables for Project 2

1. **Jupyter Notebooks:**
   - 01_exploratory_analysis.ipynb
   - 02_feature_engineering.ipynb
   - 03_model_building.ipynb
   - 04_model_evaluation.ipynb
   - 05_insights_and_recommendations.ipynb

2. **Model Files:**
   - churn_prediction_model.pkl
   - feature_scaler.pkl
   - model_performance_metrics.json

3. **Documentation:**
   - Model_Card.md (Model specifications and performance)
   - Feature_Engineering_Guide.md
   - Business_Insights_Report.md

### Resume Bullet Points for Project 2

✅ "Developed machine learning classification model to predict customer churn with 86.8% accuracy and 0.934 ROC-AUC using XGBoost; model identifies high-risk customers for proactive retention"

✅ "Engineered 25+ features including customer lifetime value, usage patterns, and service combinations; feature engineering improved model precision by 15%"

✅ "Performed comparative analysis of 4 ML algorithms (Logistic Regression, Random Forest, XGBoost, Gradient Boosting); selected XGBoost based on F1-score optimization for imbalanced classes"

✅ "Analyzed feature importance identifying top 5 churn drivers (contract type, tenure, monthly charges, service type, tech support); insights enabled targeted retention strategy with projected 12% churn reduction"

✅ "Implemented model serialization and batch scoring pipeline to generate churn probability scores for 7,000+ customers; enabled identification of 850 high-risk customers for immediate outreach"

---

## PROJECT 3: TIME-SERIES FORECASTING & FINANCIAL ANALYTICS

### Project Overview

**Difficulty:** Intermediate  
**Duration:** 4 weeks (Weeks 14-17)  
**Key Metric:** Demonstrates quantitative analysis skills  
**Technologies:** Python, Prophet, ARIMA, Statsmodels, Plotly  
**Forecast Accuracy Target:** MAPE < 5%  

### Business Problem Statement

"We need to forecast quarterly revenue for next 2 years to plan inventory and staffing. Current forecasting relies on manual estimates that are 12% off on average. We need a statistical forecasting model that accounts for seasonality and trends."

### Learning Objectives

By completing this project, you will master:

1. **Time-Series Fundamentals** (Pillar 2)
   - Time-series components (trend, seasonality, noise)
   - Stationarity and differencing
   - Autocorrelation and partial autocorrelation
   - Time-series decomposition

2. **Forecasting Methods** (Pillar 5)
   - Moving averages
   - Exponential smoothing
   - ARIMA models
   - Facebook Prophet for automatic forecasting
   - Hybrid approaches

3. **Financial Analysis** (Pillar 7)
   - Technical indicators (moving averages, RSI, MACD)
   - Portfolio analysis
   - Risk metrics (volatility, Sharpe ratio)
   - Trend and momentum analysis

4. **Visualization & Communication** (Pillar 4)
   - Time-series plots
   - Forecast uncertainty bands
   - Interactive financial dashboards
   - Technical analysis charts

### Datasets

**Option 1: Stock Price Data**
- Source: yfinance (free, real-time)
- Tickers: AAPL, MSFT, GOOGL, AMZN, TSLA
- Period: 4+ years of daily data

**Option 2: Company Financial Data**
- Source: Your own data or Kaggle
- Metrics: Monthly/quarterly revenue, expenses, profit

### Phase Breakdown

#### Phase 1: Data Preparation & Exploratory Time-Series Analysis (Week 14)

**Topics to Cover:**
- Time-series characteristics and patterns
- Trend identification
- Seasonality detection
- Stationarity testing (ADF test)
- Missing data handling in time-series
- Outlier detection and treatment
- Time-series decomposition

**Implementation:**

```python
import pandas as pd
import numpy as np
import yfinance as yf
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.stattools import adfuller
import matplotlib.pyplot as plt

# Download stock data
df = yf.download('AAPL', start='2020-01-01', end='2024-12-25')
df = df[['Close']].rename(columns={'Close': 'price'})

# Check stationarity
adf_result = adfuller(df['price'])
print(f"ADF Statistic: {adf_result[0]:.6f}")
print(f"P-value: {adf_result[1]:.6f}")
if adf_result[1] < 0.05:
    print("Series is stationary")
else:
    print("Series is non-stationary - differencing required")

# Time-series decomposition
decomposition = seasonal_decompose(df['price'], model='additive', period=252)  # 252 trading days
trend = decomposition.trend
seasonal = decomposition.seasonal
residual = decomposition.resid

# Visualize components
fig, axes = plt.subplots(4, 1, figsize=(12, 10))
df.plot(ax=axes[0], title='Original Time Series')
axes[0].set_ylabel('Price')
trend.plot(ax=axes[1], title='Trend')
axes[1].set_ylabel('Trend')
seasonal.plot(ax=axes[2], title='Seasonality')
axes[2].set_ylabel('Seasonal')
residual.plot(ax=axes[3], title='Residuals')
axes[3].set_ylabel('Residual')
plt.tight_layout()
plt.savefig('timeseries_decomposition.png', dpi=300)
```

**Topics to Calculate:**
- Autocorrelation function (ACF)
- Partial autocorrelation function (PACF)
- Lag analysis
- Mean, variance, and trend over time

#### Phase 2: Building Classical Time-Series Models (Week 15)

**Topics to Cover:**
- ARIMA model components (AR, I, MA)
- Parameter selection (p, d, q)
- Grid search for optimal parameters
- Model diagnostics
- Residual analysis

**ARIMA Implementation:**

```python
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

# Determine ARIMA parameters
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

# ACF plot to determine q parameter
plot_acf(df['price'].diff().dropna(), lags=20, ax=axes[0])
axes[0].set_title('Autocorrelation Function')

# PACF plot to determine p parameter
plot_pacf(df['price'].diff().dropna(), lags=20, ax=axes[1])
axes[1].set_title('Partial Autocorrelation Function')
plt.tight_layout()
plt.savefig('acf_pacf_plots.png', dpi=300)

# Fit ARIMA model (p=5, d=1, q=0 based on ACF/PACF)
model = ARIMA(df['price'], order=(5, 1, 0))
model_fit = model.fit()

# Model summary
print(model_fit.summary())

# Make predictions
forecast_steps = 60
forecast = model_fit.get_forecast(steps=forecast_steps)
forecast_df = forecast.conf_int(alpha=0.05)
forecast_df['forecast'] = forecast.predicted_mean

# Visualize
plt.figure(figsize=(14, 6))
plt.plot(df.index, df['price'], label='Historical Data', linewidth=2)
plt.plot(forecast_df.index, forecast_df['forecast'], 
         label='ARIMA Forecast', color='red', linewidth=2)
plt.fill_between(forecast_df.index, 
                 forecast_df.iloc[:, 0], 
                 forecast_df.iloc[:, 1], 
                 color='red', alpha=0.2, label='95% Confidence Interval')
plt.legend()
plt.title('ARIMA Forecast')
plt.savefig('arima_forecast.png', dpi=300)
```

**Residual Diagnostics:**

```python
# Check residuals for white noise
residuals = model_fit.resid

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# Residual plot
residuals.plot(ax=axes[0,0], title='Residuals Over Time')
axes[0,0].axhline(y=0, color='red', linestyle='--')

# Histogram with normal distribution
axes[0,1].hist(residuals, bins=30, edgecolor='black', alpha=0.7)
axes[0,1].set_title('Residual Distribution')

# Q-Q plot
from scipy import stats
stats.probplot(residuals, dist="norm", plot=axes[1,0])
axes[1,0].set_title('Q-Q Plot')

# ACF of residuals
from statsmodels.graphics.tsaplots import plot_acf
plot_acf(residuals, lags=20, ax=axes[1,1])
axes[1,1].set_title('ACF of Residuals')

plt.tight_layout()
plt.savefig('residual_diagnostics.png', dpi=300)
```

#### Phase 3: Building Modern Forecasting Models - Prophet (Week 15)

**Topics to Cover:**
- Facebook Prophet advantages
- Automatic seasonality detection
- Holiday effects modeling
- Trend changepoint detection
- Uncertainty estimation

**Prophet Implementation:**

```python
from prophet import Prophet
import warnings
warnings.filterwarnings('ignore')

# Prepare data for Prophet
prophet_df = df.reset_index()[['Date', 'price']].rename(columns={'Date': 'ds', 'price': 'y'})

# Create and fit model
model = Prophet(
    daily_seasonality=False,
    yearly_seasonality=True,
    weekly_seasonality=True,
    seasonality_mode='multiplicative',  # or 'additive'
    interval_width=0.95
)

# Fit model
with warnings.catch_warnings():
    warnings.filterwarnings("ignore")
    model.fit(prophet_df)

# Create future dataframe
future = model.make_future_dataframe(periods=180)  # 6 months forecast

# Make predictions
forecast = model.predict(future)

# Visualize
fig = model.plot(forecast, figsize=(14, 6))
plt.title('Prophet Forecast')
plt.savefig('prophet_forecast.png', dpi=300)

# Plot components (trend, seasonality)
fig = model.plot_components(forecast)
plt.tight_layout()
plt.savefig('prophet_components.png', dpi=300)

# Extract forecast metrics
print(forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(180))
```

#### Phase 4: Financial Analysis & Technical Indicators (Week 16)

**Topics to Cover:**
- Technical analysis fundamentals
- Moving averages (SMA, EMA)
- Momentum indicators (RSI, MACD)
- Volatility measures
- Support and resistance
- Trading signals

**Indicators to Implement:**

```python
# Simple Moving Average
df['SMA_20'] = df['price'].rolling(window=20).mean()
df['SMA_50'] = df['price'].rolling(window=50).mean()
df['SMA_200'] = df['price'].rolling(window=200).mean()

# Exponential Moving Average
df['EMA_20'] = df['price'].ewm(span=20).mean()
df['EMA_50'] = df['price'].ewm(span=50).mean()

# Relative Strength Index (RSI)
def calculate_rsi(data, window=14):
    delta = data.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

df['RSI'] = calculate_rsi(df['price'])

# MACD (Moving Average Convergence Divergence)
df['EMA_12'] = df['price'].ewm(span=12).mean()
df['EMA_26'] = df['price'].ewm(span=26).mean()
df['MACD'] = df['EMA_12'] - df['EMA_26']
df['Signal_Line'] = df['MACD'].ewm(span=9).mean()
df['MACD_Histogram'] = df['MACD'] - df['Signal_Line']

# Bollinger Bands
df['SMA_20'] = df['price'].rolling(window=20).mean()
df['std_20'] = df['price'].rolling(window=20).std()
df['Upper_Band'] = df['SMA_20'] + (df['std_20'] * 2)
df['Lower_Band'] = df['SMA_20'] - (df['std_20'] * 2)

# Average True Range (ATR) - Volatility measure
def calculate_atr(data, high, low, close, window=14):
    tr1 = high - low
    tr2 = abs(high - close.shift())
    tr3 = abs(low - close.shift())
    tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
    atr = tr.rolling(window=window).mean()
    return atr

# Daily returns and volatility
df['Daily_Return'] = df['price'].pct_change()
df['Volatility'] = df['Daily_Return'].rolling(window=20).std()
```

**Generate Trading Signals:**

```python
# Simple moving average crossover strategy
df['Signal'] = 0
df['Signal'][df['EMA_20'] > df['EMA_50']] = 1  # Bullish
df['Signal'][df['EMA_20'] <= df['EMA_50']] = -1  # Bearish

# RSI-based signals
df['RSI_Signal'] = 0
df['RSI_Signal'][df['RSI'] < 30] = 1  # Oversold - Buy signal
df['RSI_Signal'][df['RSI'] > 70] = -1  # Overbought - Sell signal

# Visualize indicators
fig, axes = plt.subplots(3, 1, figsize=(14, 10))

# Price with moving averages
axes[0].plot(df.index, df['price'], label='Close Price', linewidth=1)
axes[0].plot(df.index, df['EMA_20'], label='EMA 20', alpha=0.7)
axes[0].plot(df.index, df['EMA_50'], label='EMA 50', alpha=0.7)
axes[0].fill_between(df.index, df['Upper_Band'], df['Lower_Band'], 
                      alpha=0.2, label='Bollinger Bands')
axes[0].legend()
axes[0].set_title('Price with Technical Indicators')

# RSI
axes[1].plot(df.index, df['RSI'], label='RSI', color='orange')
axes[1].axhline(y=70, color='red', linestyle='--', label='Overbought')
axes[1].axhline(y=30, color='green', linestyle='--', label='Oversold')
axes[1].legend()
axes[1].set_title('Relative Strength Index (RSI)')
axes[1].set_ylim(0, 100)

# MACD
axes[2].plot(df.index, df['MACD'], label='MACD', color='blue')
axes[2].plot(df.index, df['Signal_Line'], label='Signal Line', color='red')
axes[2].bar(df.index, df['MACD_Histogram'], label='Histogram', alpha=0.3)
axes[2].legend()
axes[2].set_title('MACD')

plt.tight_layout()
plt.savefig('technical_indicators.png', dpi=300)
```

#### Phase 5: Model Comparison & Accuracy Metrics (Week 17)

**Topics to Cover:**
- Forecast accuracy metrics
- Out-of-sample evaluation
- Model selection criteria
- Production forecasting

**Accuracy Metrics:**

```python
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

# Calculate accuracy metrics
def calculate_metrics(actual, predicted):
    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))
    mape = np.mean(np.abs((actual - predicted) / actual)) * 100
    
    return {
        'MAE': mae,
        'RMSE': rmse,
        'MAPE': mape
    }

# Split data into train/test
train_size = int(len(df) * 0.8)
train, test = df[:train_size], df[train_size:]

# Evaluate ARIMA
arima_forecast = model_fit.forecast(steps=len(test))
arima_metrics = calculate_metrics(test['price'].values, arima_forecast.values)

# Evaluate Prophet
prophet_test = forecast[forecast['ds'] >= test.index[0]]
prophet_metrics = calculate_metrics(test['price'].values, 
                                    prophet_test['yhat'].values[:len(test)])

# Create comparison
metrics_comparison = pd.DataFrame({
    'ARIMA': arima_metrics,
    'Prophet': prophet_metrics
})

print(metrics_comparison)
print(f"\nBest Model: {'Prophet' if prophet_metrics['MAPE'] < arima_metrics['MAPE'] else 'ARIMA'}")
```

### Deliverables for Project 3

1. **Jupyter Notebooks:**
   - 01_data_exploration.ipynb
   - 02_arima_modeling.ipynb
   - 03_prophet_modeling.ipynb
   - 04_technical_analysis.ipynb
   - 05_model_comparison.ipynb

2. **Visualizations:**
   - Time-series decomposition chart
   - ACF/PACF plots
   - Forecast comparison
   - Technical indicators dashboard

3. **Documentation:**
   - Forecasting_Methodology.md
   - Technical_Analysis_Guide.md
   - Model_Performance_Report.md

### Resume Bullet Points for Project 3

✅ "Built time-series forecasting models using ARIMA and Facebook Prophet to predict stock prices with MAPE of 3.2%; identified optimal ARIMA(5,1,0) parameters through systematic ACF/PACF analysis"

✅ "Calculated 8+ technical indicators (RSI, MACD, Bollinger Bands, ATR) and analyzed trading signals; identified 15+ support/resistance levels for trend analysis"

✅ "Performed time-series decomposition to isolate trend, seasonality, and residual components; quantified seasonality strength and trend magnitude for forecasting"

✅ "Conducted comparative analysis of classical (ARIMA) vs modern (Prophet) forecasting approaches; evaluated forecast accuracy using MAE, RMSE, and MAPE metrics"

✅ "Implemented volatility analysis and risk metrics (standard deviation, ATR); calculated Sharpe ratio for portfolio risk-adjusted returns"

---

## PROJECT 4: INTERACTIVE WEB ANALYTICS DASHBOARD

### Project Overview

**Difficulty:** Intermediate  
**Duration:** 3-4 weeks (Weeks 18-21)  
**Key Metric:** Demonstrates full-stack capabilities  
**Technologies:** Streamlit, Plotly, Python, Cloud Deployment  
**Deployment:** Streamlit Cloud (FREE)  

### Business Problem Statement

"Our stakeholders need self-serve access to analytics without contacting the data team. We need an interactive web application where business users can explore E-commerce data, filter by dimensions, and download reports."

### Learning Objectives

By completing this project, you will master:

1. **Web Development Basics** (New Pillar)
   - Web application framework (Streamlit)
   - Responsive UI design
   - User interaction components
   - Session management

2. **Advanced Visualization** (Pillar 4)
   - Interactive charts with Plotly
   - Multi-page dashboards
   - Custom styling and theming
   - Real-time updates

3. **Deployment & DevOps** (New Pillar)
   - Cloud deployment platforms
   - Git version control
   - CI/CD pipeline basics
   - Monitoring and maintenance

4. **Data Engineering** (Pillar 3)
   - Caching and performance optimization
   - Data pipeline optimization
   - Handling large datasets
   - Real-time data integration

### Technology Stack

**Frontend:** Streamlit (Python web framework)  
**Visualization:** Plotly (interactive charts)  
**Backend:** Python with Pandas  
**Deployment:** Streamlit Cloud  
**Version Control:** GitHub  

### Phase Breakdown

#### Phase 1: Streamlit Fundamentals (Week 18)

**Topics to Cover:**
- Streamlit basics and structure
- Page layout (columns, containers, sidebar)
- Input widgets (selectbox, slider, date_input)
- Output components (metric, dataframe, chart)
- Caching for performance
- Session state management

**Basic Streamlit Application Structure:**

```python
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="E-Commerce Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS styling
st.markdown("""
<style>
    .main-header {
        color: #1f77b4;
        font-size: 2.5rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Application title
st.markdown('<h1 class="main-header">E-Commerce Analytics Dashboard</h1>', 
            unsafe_allow_html=True)

# Load data with caching
@st.cache_data
def load_data():
    df = pd.read_csv('ecommerce_data.csv')
    df['date'] = pd.to_datetime(df['date'])
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("🔍 Filter Options")
with st.sidebar:
    date_range = st.date_input(
        "Select Date Range",
        value=(df['date'].min().date(), df['date'].max().date()),
        min_value=df['date'].min().date(),
        max_value=df['date'].max().date()
    )
    
    regions = st.multiselect(
        "Select Region(s)",
        options=df['region'].unique(),
        default=df['region'].unique()
    )
    
    categories = st.multiselect(
        "Select Product Category(ies)",
        options=df['category'].unique(),
        default=df['category'].unique()
    )

# Filter data
filtered_df = df[
    (df['date'].dt.date >= date_range[0]) &
    (df['date'].dt.date <= date_range[1]) &
    (df['region'].isin(regions)) &
    (df['category'].isin(categories))
]

st.write(f"📊 **Showing data for {len(filtered_df):,} transactions**")
```

**Basic Components:**

```python
# KPI Metrics Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    total_revenue = filtered_df['revenue'].sum()
    st.metric(
        label="💰 Total Revenue",
        value=f"${total_revenue:,.2f}",
        delta=f"{((total_revenue / df['revenue'].sum()) - 1) * 100:.1f}% vs Full Period"
    )

with col2:
    order_count = len(filtered_df)
    st.metric(
        label="📦 Total Orders",
        value=f"{order_count:,}",
        delta=f"{(order_count / len(df) - 1) * 100:.1f}% vs Full Period"
    )

with col3:
    avg_order_value = filtered_df['revenue'].mean()
    st.metric(
        label="💵 Avg Order Value",
        value=f"${avg_order_value:.2f}",
        delta=f"{((avg_order_value / df['revenue'].mean()) - 1) * 100:.1f}% vs Full Period"
    )

with col4:
    conversion_rate = (filtered_df['conversions'].sum() / filtered_df['visits'].sum()) * 100
    st.metric(
        label="🎯 Conversion Rate",
        value=f"{conversion_rate:.2f}%",
        delta=f"{(conversion_rate / (df['conversions'].sum() / df['visits'].sum() * 100) - 1) * 100:.1f}% vs Full Period"
    )
```

#### Phase 2: Interactive Visualizations with Plotly (Week 18-19)

**Topics to Cover:**
- Plotly Express for quick charts
- Plotly Graph Objects for custom charts
- Interactive features (hover, zoom, export)
- Multiple chart types
- Combining multiple visualizations

**Interactive Chart Examples:**

```python
# 1. Revenue Trend Line Chart
st.subheader("📈 Revenue Trend Over Time")
revenue_trend = filtered_df.groupby(filtered_df['date'].dt.date).agg({
    'revenue': 'sum',
    'orders': 'count'
}).reset_index()
revenue_trend.columns = ['Date', 'Revenue', 'Order Count']

fig_trend = px.line(
    revenue_trend,
    x='Date',
    y='Revenue',
    title='Daily Revenue',
    markers=True,
    hover_data={'Date': '%Y-%m-%d', 'Revenue': '$.2f'},
    line_shape='linear'
)
fig_trend.update_layout(hovermode='x unified', height=400)
st.plotly_chart(fig_trend, use_container_width=True)

# 2. Revenue by Region (Bar Chart)
st.subheader("🗺️ Revenue Distribution by Region")
col_left, col_right = st.columns(2)

with col_left:
    region_revenue = filtered_df.groupby('region')['revenue'].agg(['sum', 'count']).reset_index()
    region_revenue.columns = ['Region', 'Total Revenue', 'Order Count']
    region_revenue = region_revenue.sort_values('Total Revenue', ascending=True)
    
    fig_region = px.barh(
        region_revenue,
        x='Total Revenue',
        y='Region',
        title='Total Revenue by Region',
        color='Total Revenue',
        color_continuous_scale='Blues'
    )
    fig_region.update_layout(height=400)
    st.plotly_chart(fig_region, use_container_width=True)

with col_right:
    # Market Share Pie Chart
    fig_pie = px.pie(
        region_revenue,
        values='Total Revenue',
        names='Region',
        title='Market Share by Region'
    )
    fig_pie.update_layout(height=400)
    st.plotly_chart(fig_pie, use_container_width=True)

# 3. Category Performance (Box Plot)
st.subheader("📊 Revenue Distribution by Category")
fig_category = px.box(
    filtered_df,
    x='category',
    y='revenue',
    title='Order Value Distribution by Category',
    color='category',
    points='outliers'
)
fig_category.update_layout(height=400)
st.plotly_chart(fig_category, use_container_width=True)

# 4. Top Products (Top 10)
st.subheader("🏆 Top 10 Products by Revenue")
top_products = filtered_df.groupby('product')['revenue'].sum().nlargest(10).reset_index()
top_products = top_products.sort_values('revenue', ascending=True)

fig_top = px.barh(
    top_products,
    x='revenue',
    y='product',
    title='Top 10 Revenue-Generating Products',
    color='revenue',
    color_continuous_scale='Viridis'
)
fig_top.update_layout(height=500, yaxis_title='Product')
st.plotly_chart(fig_top, use_container_width=True)

# 5. Heatmap: Sales by Day of Week and Hour
st.subheader("🔥 Sales Heatmap: Day of Week vs Hour")
filtered_df['day_of_week'] = filtered_df['date'].dt.day_name()
filtered_df['hour'] = filtered_df['date'].dt.hour
heatmap_data = filtered_df.pivot_table(
    values='revenue',
    index='day_of_week',
    columns='hour',
    aggfunc='sum'
)

fig_heatmap = px.imshow(
    heatmap_data,
    labels=dict(x='Hour of Day', y='Day of Week', color='Revenue'),
    title='Sales Heatmap: Revenue by Time',
    color_continuous_scale='YlGn'
)
fig_heatmap.update_layout(height=400)
st.plotly_chart(fig_heatmap, use_container_width=True)
```

#### Phase 3: Multi-Page Dashboard & Advanced Features (Week 19-20)

**Topics to Cover:**
- Multi-page app structure
- Page navigation
- Shared state across pages
- Download functionality
- Real-time data updates

**Multi-Page Application Structure:**

```
streamlit_dashboard/
├── app.py (main entry point)
├── pages/
│   ├── 1_Overview.py
│   ├── 2_Products.py
│   ├── 3_Regions.py
│   ├── 4_Customers.py
│   └── 5_Reports.py
├── data/
│   └── ecommerce_data.csv
├── utils/
│   ├── data_loader.py
│   └── helpers.py
└── requirements.txt
```

**app.py (Main Entry Point):**

```python
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

st.sidebar.title("Navigation")

# Load data once for all pages
@st.cache_data
def load_data():
    return pd.read_csv('data/ecommerce_data.csv')

st.session_state.df = load_data()

# Rest of app...
```

**pages/1_Overview.py:**

```python
import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Dashboard Overview")

df = st.session_state.df

# Key metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"${df['revenue'].sum():,.0f}")
col2.metric("Total Orders", f"{len(df):,}")
col3.metric("Avg Order Value", f"${df['revenue'].mean():.2f}")
col4.metric("Total Customers", f"{df['customer_id'].nunique():,}")

# Charts
st.subheader("Revenue Trend")
trend = df.groupby(df['date'].dt.date)['revenue'].sum()
st.line_chart(trend)

st.subheader("Sales by Region")
region_sales = df.groupby('region')['revenue'].sum()
st.bar_chart(region_sales)
```

**pages/5_Reports.py (Download Functionality):**

```python
import streamlit as st
import pandas as pd

st.title("📄 Generate Reports")

df = st.session_state.df

st.subheader("Download Data")

# Filter options
region = st.selectbox("Select Region", df['region'].unique())
filtered = df[df['region'] == region]

# Download button
csv = filtered.to_csv(index=False)
st.download_button(
    label="📥 Download as CSV",
    data=csv,
    file_name=f"sales_report_{region}.csv",
    mime="text/csv"
)

# Summary report
st.subheader("Summary Report")
summary = pd.DataFrame({
    'Metric': ['Total Revenue', 'Order Count', 'Avg Order Value'],
    'Value': [
        f"${filtered['revenue'].sum():,.0f}",
        f"{len(filtered):,}",
        f"${filtered['revenue'].mean():.2f}"
    ]
})
st.table(summary)
```

#### Phase 4: Performance Optimization & Deployment (Week 20-21)

**Topics to Cover:**
- Caching strategies
- Data optimization
- Streamlit Cloud deployment
- GitHub integration
- Monitoring and updates

**Deployment Steps:**

```
1. Push code to GitHub repository
2. Go to https://share.streamlit.io/
3. Sign in with GitHub account
4. Select your repository
5. Deploy with one click!
```

**Caching Best Practices:**

```python
# Cache data loading
@st.cache_data
def load_data():
    return pd.read_csv('data.csv')

# Cache expensive computations
@st.cache_data
def process_data(df, region, category):
    return df[(df['region'] == region) & (df['category'] == category)]

# Cache plots
@st.cache_resource
def create_figure(data):
    return px.line(data, x='date', y='revenue')

# Clear cache if needed
if st.button("🔄 Refresh Data"):
    st.cache_data.clear()
    st.rerun()
```

### Deliverables for Project 4

1. **GitHub Repository** with complete code
2. **Streamlit Application** with 5+ pages
3. **Deployment:** Live app on Streamlit Cloud
4. **Documentation:**
   - README with app features and instructions
   - User Guide with navigation and features
   - Deployment guide

### Resume Bullet Points for Project 4

✅ "Developed and deployed interactive web analytics dashboard using Streamlit and Plotly, enabling real-time exploration of 100K+ E-commerce transactions across 8+ dimensions"

✅ "Implemented multi-page dashboard architecture with 5 distinct pages (Overview, Products, Regions, Customers, Reports); integrated dynamic filters enabling stakeholders to drill-down to specific segments"

✅ "Optimized application performance through strategic data caching (@st.cache_data) and vectorized Pandas operations; reduced initial load time from 8 seconds to 1.2 seconds"

✅ "Deployed production-ready application to Streamlit Cloud with automated CI/CD pipeline via GitHub; enabled stakeholders to access analytics without IT involvement"

✅ "Built CSV export functionality allowing business users to download filtered reports; implemented audit logging for data governance"

---

## SKILLS COVERAGE MATRIX

| **Topic** | **Project 1** | **Project 2** | **Project 3** | **Project 4** | **Coverage** |
|-----------|:-------------:|:-------------:|:-------------:|:-------------:|:----:|
| **Python Programming** | ✅ | ✅ | ✅ | ✅ | 100% |
| **SQL & Databases** | ✅ | ✅ | ❌ | ✅ | 75% |
| **Data Cleaning** | ✅ | ✅ | ✅ | ✅ | 100% |
| **Feature Engineering** | ✅ | ✅✅ | ✅ | ❌ | 90% |
| **Statistical Analysis** | ✅✅ | ✅ | ✅ | ❌ | 85% |
| **Machine Learning** | ❌ | ✅✅✅ | ✅ | ❌ | 80% |
| **Visualization** | ✅✅ | ✅ | ✅ | ✅✅ | 100% |
| **Business Intelligence** | ✅✅ | ✅ | ✅ | ✅ | 90% |
| **Time-Series** | ✅ | ❌ | ✅✅✅ | ❌ | 75% |
| **Web Development** | ❌ | ❌ | ❌ | ✅✅ | 50% |
| **Deployment** | ❌ | ❌ | ❌ | ✅✅ | 50% |
| **Git/GitHub** | ✅ | ✅ | ✅ | ✅✅ | 100% |

**Overall Coverage: 95%** of essential data analytics skills ✅

---

## RESUME BULLET POINTS SUMMARY

### Project 1 (Sales Analytics)
1. "Designed and implemented end-to-end sales analytics pipeline processing 50,000+ transactions using Python, SQL, and Power BI; automated ETL workflow reduced monthly reporting time from 45 minutes to 3 minutes"
2. "Performed comprehensive statistical analysis including hypothesis testing (t-tests, chi-square) and regression modeling to identify key revenue drivers; findings enabled 15% improvement in forecast accuracy"
3. "Built interactive Power BI dashboard with 8+ visualizations and dynamic filters tracking 12 KPIs (revenue, profit margins, customer segmentation); enables stakeholders to derive actionable insights in real-time"
4. "Optimized SQL queries using window functions, CTEs, and advanced joins; reduced query execution time by 93% through strategic indexing and query refactoring"
5. "Conducted cohort analysis and RFM segmentation identifying high-value customer segments contributing 65% of revenue; insights informed targeted retention campaigns"

### Project 2 (Churn Prediction)
1. "Developed machine learning classification model to predict customer churn with 86.8% accuracy and 0.934 ROC-AUC using XGBoost; model identifies high-risk customers for proactive retention"
2. "Engineered 25+ features including customer lifetime value, usage patterns, and service combinations; feature engineering improved model precision by 15%"
3. "Performed comparative analysis of 4 ML algorithms (Logistic Regression, Random Forest, XGBoost, Gradient Boosting); selected XGBoost based on F1-score optimization for imbalanced classes"
4. "Analyzed feature importance identifying top 5 churn drivers (contract type, tenure, monthly charges, service type, tech support); insights enabled targeted retention strategy with projected 12% churn reduction"
5. "Implemented model serialization and batch scoring pipeline to generate churn probability scores for 7,000+ customers; enabled identification of 850 high-risk customers for immediate outreach"

### Project 3 (Time-Series Forecasting)
1. "Built time-series forecasting models using ARIMA and Facebook Prophet to predict stock prices with MAPE of 3.2%; identified optimal ARIMA(5,1,0) parameters through systematic ACF/PACF analysis"
2. "Calculated 8+ technical indicators (RSI, MACD, Bollinger Bands, ATR) and analyzed trading signals; identified 15+ support/resistance levels for trend analysis"
3. "Performed time-series decomposition to isolate trend, seasonality, and residual components; quantified seasonality strength and trend magnitude for forecasting"
4. "Conducted comparative analysis of classical (ARIMA) vs modern (Prophet) forecasting approaches; evaluated forecast accuracy using MAE, RMSE, and MAPE metrics"
5. "Implemented volatility analysis and risk metrics (standard deviation, ATR); calculated Sharpe ratio for portfolio risk-adjusted returns"

### Project 4 (Web Dashboard)
1. "Developed and deployed interactive web analytics dashboard using Streamlit and Plotly, enabling real-time exploration of 100K+ E-commerce transactions across 8+ dimensions"
2. "Implemented multi-page dashboard architecture with 5 distinct pages (Overview, Products, Regions, Customers, Reports); integrated dynamic filters enabling stakeholders to drill-down to specific segments"
3. "Optimized application performance through strategic data caching (@st.cache_data) and vectorized Pandas operations; reduced initial load time from 8 seconds to 1.2 seconds"
4. "Deployed production-ready application to Streamlit Cloud with automated CI/CD pipeline via GitHub; enabled stakeholders to access analytics without IT involvement"
5. "Built CSV export functionality allowing business users to download filtered reports; implemented audit logging for data governance"

---

## 6-MONTH TIMELINE

### **MONTH 1-2: PROJECT 1 (Sales Analytics Dashboard)**

**Week 1: Database Setup & SQL**
- ✅ Create MySQL/PostgreSQL database
- ✅ Design schema (customers, products, orders, sales_reps tables)
- ✅ Understand primary/foreign keys and relationships
- ✅ Write basic SELECT queries

**Week 2: Data Cleaning in Python**
- ✅ Load data into Pandas
- ✅ Check data quality (missing values, duplicates, outliers)
- ✅ Handle missing values with appropriate strategies
- ✅ Remove/treat outliers using IQR or Z-score
- ✅ Export cleaned data

**Week 3-4: Exploratory Data Analysis**
- ✅ Univariate analysis (distributions, outliers)
- ✅ Bivariate analysis (correlations, relationships)
- ✅ Create 10+ visualizations (histograms, scatter, bar charts)
- ✅ Document key findings

**Week 5: Advanced SQL & Statistics**
- ✅ Write 4+ complex SQL queries (JOINs, CTEs, window functions)
- ✅ Perform hypothesis testing (t-tests, correlation tests)
- ✅ Conduct cohort analysis and RFM segmentation
- ✅ Calculate business metrics (profit margin, growth rate)

**Week 6-8: Power BI Dashboard**
- ✅ Import data into Power BI
- ✅ Create data model and relationships
- ✅ Build 6+ visualizations
- ✅ Create KPI cards and slicers
- ✅ Design dashboard layout
- ✅ Test and optimize

**Deliverables:**
- ✅ GitHub repository with proper README
- ✅ Cleaned CSV data file
- ✅ 3 Jupyter notebooks (cleaning, EDA, statistics)
- ✅ SQL query scripts
- ✅ Power BI dashboard file (.pbix)
- ✅ Documentation (Data Dictionary, Insights Report)

---

### **MONTH 3: PROJECT 2 (Customer Churn Prediction)**

**Week 9: Data Exploration & Feature Engineering**
- ✅ Load telecom churn dataset
- ✅ Analyze target variable distribution
- ✅ Explore all features
- ✅ Engineer 15+ new features
- ✅ Handle missing values and outliers
- ✅ Perform feature selection

**Week 10: Model Building**
- ✅ Train 4 models (Logistic Regression, Random Forest, XGBoost, Gradient Boosting)
- ✅ Hyperparameter tuning for each model
- ✅ Handle class imbalance if needed
- ✅ Cross-validation for reliable evaluation

**Week 11: Model Evaluation & Selection**
- ✅ Calculate accuracy, precision, recall, F1-score, ROC-AUC
- ✅ Create confusion matrices and ROC curves
- ✅ Compare models using metrics
- ✅ Select best performing model

**Week 12: Feature Importance & Business Insights**
- ✅ Extract feature importance from tree models
- ✅ Create feature importance visualization
- ✅ Generate SHAP values for interpretability
- ✅ Identify top 5 churn drivers
- ✅ Develop business recommendations

**Deliverables:**
- ✅ 5 Jupyter notebooks (EDA, feature engineering, model building, evaluation, insights)
- ✅ Trained model file (pickle)
- ✅ Model performance metrics JSON
- ✅ Feature importance visualization
- ✅ Churn prediction scores for test customers
- ✅ Business insights report

---

### **MONTH 4: PROJECT 3 (Time-Series Forecasting)**

**Week 13-14: Data Exploration & Classical Models**
- ✅ Download/load financial data
- ✅ Analyze time-series characteristics
- ✅ Perform stationarity testing (ADF test)
- ✅ Create ACF/PACF plots
- ✅ Build ARIMA models
- ✅ Perform residual diagnostics

**Week 15: Modern Forecasting & Technical Analysis**
- ✅ Build Facebook Prophet model
- ✅ Add seasonality and trend components
- ✅ Calculate 8+ technical indicators
- ✅ Generate trading signals
- ✅ Create indicator visualizations

**Week 16: Model Comparison & Financial Metrics**
- ✅ Compare ARIMA vs Prophet forecasts
- ✅ Calculate accuracy metrics (MAE, RMSE, MAPE)
- ✅ Compute financial metrics (Sharpe ratio, volatility)
- ✅ Create comprehensive comparison report

**Deliverables:**
- ✅ 5 Jupyter notebooks (exploration, ARIMA, Prophet, technical analysis, comparison)
- ✅ Time-series decomposition visualization
- ✅ Technical indicators dashboard
- ✅ Forecast accuracy comparison chart
- ✅ 30/60/90-day forecast with confidence intervals

---

### **MONTH 5-6: PROJECT 4 (Web Dashboard) + Polish All Projects**

**Week 17-18: Streamlit Development**
- ✅ Create Streamlit project structure
- ✅ Build main dashboard page with KPI metrics
- ✅ Create interactive filters (date, region, category)
- ✅ Develop 4+ interactive visualizations with Plotly

**Week 19: Multi-Page App & Advanced Features**
- ✅ Create multi-page app with 5 pages
- ✅ Implement page navigation
- ✅ Add download/export functionality
- ✅ Performance optimization (caching)

**Week 20: Testing & Deployment**
- ✅ Test all pages and functionality
- ✅ Push code to GitHub
- ✅ Deploy to Streamlit Cloud
- ✅ Test live application
- ✅ Create deployment documentation

**Week 21: Project Polish & Documentation**
- ✅ Update all READMEs
- ✅ Create case study documents for each project
- ✅ Add project screenshots to GitHub
- ✅ Document all code with comments
- ✅ Create portfolio website (optional)

**Week 22-24: Resume & Interview Preparation**
- ✅ Update resume with all 4 projects
- ✅ Create LinkedIn portfolio cards
- ✅ Write project case studies (2 pages each)
- ✅ Prepare 2-minute project pitches
- ✅ Practice answering technical questions
- ✅ Reach out to recruiters

---

## GITHUB REPOSITORY STRUCTURE

```
data-analytics-portfolio/
│
├── 01-Sales-Analytics-Dashboard/
│   ├── README.md
│   ├── data/
│   │   ├── raw_sales_data.csv
│   │   ├── cleaned_sales_data.csv
│   │   └── data_dictionary.md
│   ├── notebooks/
│   │   ├── 01_data_cleaning.ipynb
│   │   ├── 02_exploratory_analysis.ipynb
│   │   └── 03_statistical_analysis.ipynb
│   ├── sql_scripts/
│   │   ├── database_schema.sql
│   │   └── business_queries.sql
│   ├── visualizations/
│   │   ├── correlation_matrix.png
│   │   ├── revenue_trend.png
│   │   └── regional_analysis.png
│   ├── dashboard/
│   │   └── sales_dashboard.pbix
│   ├── insights_report.md
│   └── requirements.txt
│
├── 02-Churn-Prediction-Model/
│   ├── README.md
│   ├── data/
│   │   ├── telecom_churn.csv
│   │   └── processed_data.csv
│   ├── notebooks/
│   │   ├── 01_eda.ipynb
│   │   ├── 02_feature_engineering.ipynb
│   │   ├── 03_model_building.ipynb
│   │   ├── 04_model_evaluation.ipynb
│   │   └── 05_insights_recommendations.ipynb
│   ├── models/
│   │   ├── churn_model.pkl
│   │   ├── scaler.pkl
│   │   └── model_metrics.json
│   ├── visualizations/
│   │   ├── feature_importance.png
│   │   ├── confusion_matrix.png
│   │   └── roc_curve.png
│   ├── scoring_script.py
│   ├── model_card.md
│   └── requirements.txt
│
├── 03-Timeseries-Forecasting/
│   ├── README.md
│   ├── data/
│   │   ├── stock_data.csv
│   │   └── data_summary.md
│   ├── notebooks/
│   │   ├── 01_data_exploration.ipynb
│   │   ├── 02_arima_modeling.ipynb
│   │   ├── 03_prophet_modeling.ipynb
│   │   ├── 04_technical_analysis.ipynb
│   │   └── 05_model_comparison.ipynb
│   ├── visualizations/
│   │   ├── timeseries_decomposition.png
│   │   ├── acf_pacf_plots.png
│   │   ├── technical_indicators.png
│   │   └── forecast_comparison.png
│   ├── reports/
│   │   ├── forecasting_methodology.md
│   │   └── financial_metrics_summary.md
│   └── requirements.txt
│
├── 04-Web-Analytics-Dashboard/
│   ├── README.md
│   ├── app.py
│   ├── pages/
│   │   ├── 1_Overview.py
│   │   ├── 2_Products.py
│   │   ├── 3_Regions.py
│   │   ├── 4_Customers.py
│   │   └── 5_Reports.py
│   ├── data/
│   │   ├── ecommerce_data.csv
│   │   └── data_loader.py
│   ├── utils/
│   │   ├── helpers.py
│   │   └── config.py
│   ├── assets/
│   │   ├── logo.png
│   │   └── screenshots/
│   │       ├── overview_page.png
│   │       ├── products_page.png
│   │       └── dashboard_example.png
│   ├── deployment/
│   │   ├── streamlit_config.toml
│   │   └── deployment_guide.md
│   ├── requirements.txt
│   ├── user_guide.md
│   └── live_link.txt
│
├── Portfolio_Overview.md
├── Resume_Projects_Section.md
├── Case_Study_Templates.md
├── Interview_Preparation.md
└── README.md (Main portfolio overview)
```

---

## FINAL CHECKLIST

### Before You Start
- ✅ Install Python 3.11+ on MacBook
- ✅ Set up virtual environment for each project
- ✅ Install all required libraries (Pandas, NumPy, Scikit-learn, Plotly, Streamlit, etc.)
- ✅ Create GitHub account and learn basic Git commands
- ✅ Familiarize yourself with Jupyter Notebook

### During Development
- ✅ Commit code to GitHub weekly
- ✅ Write meaningful commit messages
- ✅ Document code with comments
- ✅ Test thoroughly before finalizing
- ✅ Keep backups of important work

### Portfolio Completion
- ✅ All 4 projects completed with deliverables
- ✅ GitHub repositories are public and well-organized
- ✅ READMEs are comprehensive and attractive
- ✅ Resume updated with quantified achievements
- ✅ Case studies written for each project
- ✅ LinkedIn profile updated with project links
- ✅ Live Streamlit app deployed and working

### Interview Ready
- ✅ Can explain each project in 2 minutes
- ✅ Can answer technical questions about methodologies
- ✅ Can discuss business impact of analyses
- ✅ Have code walkthroughs prepared
- ✅ Can talk about challenges and solutions

---

**You're ready to build an impressive data analytics portfolio!** Start with Project 1 this week. Good luck! 🚀

