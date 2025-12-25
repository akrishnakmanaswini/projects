import streamlit as st
import pandas as pd
import plotly.express as px
import os
import glob

st.set_page_config(page_title="E-Commerce Dashboard", page_icon="🛍️", layout="wide")

@st.cache_data
def load_data():
    # Attempt to find the CSV file in the data directory
    # Kaggle dataset 'thedevastator/e-commerce-sales-dataset' might unzip to various names
    search_path = 'data/*.csv'
    files = glob.glob(search_path)
    
    if not files:
        return None
        
    # Pick the largest CSV file, assuming it's the main dataset
    file_path = max(files, key=os.path.getsize)
    
    try:
        df = pd.read_csv(file_path, encoding='ISO-8859-1') # specific encoding often needed
        
        # Standardize standard columns if they exist (Amazon/Ecommerce dataset varies)
        # Common columns: 'Date', 'Amount', 'Category', 'Status'
        
        # Try to parse Date
        if 'Date' in df.columns:
            df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        elif 'Order Date' in df.columns:
            df['Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
            
        return df
    except Exception as e:
        st.error(f"Error loading file: {e}")
        return None

df = load_data()

st.title("E-Commerce Analytics Dashboard")

if df is None:
    st.warning("""
    **Waiting for Data...**
    
    Please run the following command to download the dataset:
    ```bash
    kaggle datasets download -d thedevastator/e-commerce-sales-dataset -p ./data/ --unzip
    ```
    """)
else:
    st.success(f"Loaded Data: {len(df):,} records")
    st.dataframe(df.head())
    
    # Dynamic Visualization based on available columns
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
    cat_cols = df.select_dtypes(include=['object']).columns.tolist()
    
    col1, col2 = st.columns(2)
    
    if numeric_cols and cat_cols:
        with col1:
            x_axis = st.selectbox("Select X Axis", cat_cols, index=0)
            y_axis = st.selectbox("Select Y Axis", numeric_cols, index=0)
            
            # Aggregate
            grouped = df.groupby(x_axis)[y_axis].sum().reset_index().sort_values(y_axis, ascending=False).head(10)
            fig = px.bar(grouped, x=y_axis, y=x_axis, orientation='h', title=f"Top 10 {x_axis} by {y_axis}")
            st.plotly_chart(fig, use_container_width=True)
