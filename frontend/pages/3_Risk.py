import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://localhost:8000"

st.title("⚠️ Supply Chain Risk Dashboard")

summary = requests.get(f"{API_URL}/risk/summary").json()

k1, k2, k3, k4 = st.columns(4)
k1.metric("🔴 High Stockout Risk", summary['high_stockout'])
k2.metric("🟠 High Overstock Risk", summary['high_overstock'])
k3.metric("🟡 Slow-Moving", summary['slow_moving'])
k4.metric("🟢 No Risk", summary['no_risk'])

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    stockout_dist = requests.get(f"{API_URL}/risk/stockout-distribution").json()
    df1 = pd.DataFrame(list(stockout_dist.items()), columns=['level','count'])
    fig1 = px.bar(df1, x='level', y='count', title="Stockout Risk Distribution")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    overstock_dist = requests.get(f"{API_URL}/risk/overstock-distribution").json()
    df2 = pd.DataFrame(list(overstock_dist.items()), columns=['level','count'])
    fig2 = px.bar(df2, x='level', y='count', title="Overstock Risk Distribution")
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")
all_risk = requests.get(f"{API_URL}/risk/all").json()
st.dataframe(pd.DataFrame(all_risk), use_container_width=True)