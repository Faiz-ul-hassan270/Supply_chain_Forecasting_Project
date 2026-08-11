import streamlit as st
import requests
import pandas as pd

API_URL = "http://localhost:8000"

st.title("🛒 Procurement Recommendations")

reorder = requests.get(f"{API_URL}/inventory/reorder-needed").json()
df = pd.DataFrame(reorder)

if 'priority' in df.columns:
    k1, k2 = st.columns(2)
    k1.metric("🚨 Urgent", (df['priority']=='URGENT').sum())
    k2.metric("📋 Normal", (df['priority']=='NORMAL').sum())

st.dataframe(df, use_container_width=True)