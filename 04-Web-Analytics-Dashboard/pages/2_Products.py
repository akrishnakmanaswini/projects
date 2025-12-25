import streamlit as st
import plotly.express as px

st.title("🛍️ Product Analysis")

df = st.session_state['data']

# Top products
top_products = df.groupby('product')['revenue'].sum().sort_values(ascending=False).reset_index()

fig_bar = px.bar(top_products, x='revenue', y='product', orientation='h', title='Top Products by Revenue')
st.plotly_chart(fig_bar, use_container_width=True)
