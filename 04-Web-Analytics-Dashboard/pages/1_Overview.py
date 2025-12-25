import streamlit as st
import plotly.express as px

st.title("📊 Dashboard Overview")

df = st.session_state['data']

# Revenue over time
revenue_daily = df.groupby('date')['revenue'].sum().reset_index()
fig_line = px.line(revenue_daily, x='date', y='revenue', title='Daily Revenue Trend')
st.plotly_chart(fig_line, use_container_width=True)

# Sales by Category
fig_pie = px.pie(df, values='revenue', names='category', title='Revenue by Category')
st.plotly_chart(fig_pie)
