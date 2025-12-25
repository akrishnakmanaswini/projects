import streamlit as st
import plotly.express as px

st.title("🗺️ Regional Analysis")

df = st.session_state['data']

# Sales by Region
fig_bar = px.bar(df.groupby('region')['revenue'].sum().reset_index(), x='region', y='revenue', title='Revenue by Region')
st.plotly_chart(fig_bar, use_container_width=True)
