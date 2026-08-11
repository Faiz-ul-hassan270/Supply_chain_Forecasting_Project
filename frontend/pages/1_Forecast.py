import streamlit as st
import requests
import plotly.express as px
import pandas as pd

API_URL = "http://localhost:8000"

st.title("📈 Demand Forecast")

products = requests.get(f"{API_URL}/forecast/products").json()
item = st.selectbox("Select Product", products)

stores = requests.get(f"{API_URL}/forecast/stores/{item}").json()
store = st.selectbox("Select Store", stores)

data = requests.get(f"{API_URL}/forecast/{item}/{store}").json()

k1, k2, k3, k4 = st.columns(4)
k1.metric("Average Daily Demand", f"{data['avg_daily_demand']:.1f}")
k2.metric("Demand Volatility", f"{data['demand_volatility']:.1f}")
k3.metric("Peak Demand", f"{data['peak_demand']:.0f}")
k4.metric("Total Units Sold", f"{data['total_units_sold']:,.0f}")

df_chart = pd.DataFrame({'date': data['dates'], 'units_sold': data['values']})
fig = px.line(df_chart, x='date', y='units_sold', title=f"{item} — {store}")
st.plotly_chart(fig, use_container_width=True)