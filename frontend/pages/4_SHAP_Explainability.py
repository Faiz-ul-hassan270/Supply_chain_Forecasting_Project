import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://localhost:8000"

st.title("🔍 Explainable AI — Why Did Demand Change?")

max_idx = requests.get(f"{API_URL}/shap/max-index").json()['max_index']
index = st.slider("Select Prediction Index", 0, max_idx, 0)

data = requests.get(f"{API_URL}/shap/explain/{index}").json()

k1, k2 = st.columns(2)
k1.metric("Base Value", f"{data['base_value']:.2f}")
k2.metric("Final Prediction", f"{data['final_prediction']:.2f}")

explanation_df = pd.DataFrame(data['explanation'])

fig = px.bar(explanation_df.head(10), x='impact', y='feature', orientation='h',
             color='impact', color_continuous_scale='RdYlGn')
st.plotly_chart(fig, use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    st.markdown("#### ✅ Increasing Demand")
    st.dataframe(explanation_df[explanation_df['impact']>0].head(5))
with col2:
    st.markdown("#### ❌ Decreasing Demand")
    st.dataframe(explanation_df[explanation_df['impact']<0].head(5))