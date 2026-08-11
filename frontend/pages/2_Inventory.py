import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://localhost:8000"

st.title("📦 Inventory Optimization")

summary = requests.get(f"{API_URL}/inventory/summary").json()

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Items", summary['total_items'])
k2.metric("Needs Reorder", summary['needs_reorder'])
k3.metric("Avg Stock", f"{summary['avg_stock']:.0f}")
k4.metric("Avg EOQ", f"{summary['avg_eoq']:.0f}")

st.markdown("---")

tab1, tab2 = st.tabs(["📋 All Inventory", "🚨 Needs Reorder"])

with tab1:
    all_inv = requests.get(f"{API_URL}/inventory/all").json()
    st.dataframe(pd.DataFrame(all_inv), use_container_width=True)

with tab2:
    reorder = requests.get(f"{API_URL}/inventory/reorder-needed").json()
    df_reorder = pd.DataFrame(reorder)
    st.dataframe(df_reorder, use_container_width=True)
    
    if not df_reorder.empty:
        fig = px.bar(df_reorder.head(15), x='item_id', y='reorder_point', color='reorder_point')
        st.plotly_chart(fig, use_container_width=True)