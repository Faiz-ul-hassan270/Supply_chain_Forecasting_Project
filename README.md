# 📦 Enterprise Supply Chain Demand Forecasting & Inventory Optimization Platform

> An end-to-end AI-powered platform that forecasts product demand, optimizes inventory levels, detects supply chain risk, and explains its own predictions — built on real Walmart (M5) sales data enriched with a synthetic supplier and warehouse layer.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-teal)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![CatBoost](https://img.shields.io/badge/Model-CatBoost-orange)
![SHAP](https://img.shields.io/badge/Explainability-SHAP-yellow)

---

## 🎯 Overview

Retailers managing thousands of products across multiple warehouses face a constant balancing act — too little stock causes stockouts and lost sales, too much stock ties up capital and warehouse space.

This project builds a machine learning system that:

- 📈 Predicts future product demand using a tuned **CatBoost** model
- 📦 Converts predictions into concrete inventory decisions — **Reorder Point, Safety Stock, EOQ**
- ⚠️ Flags supply chain risk — stockout risk, overstock risk, slow-moving inventory, supplier delay risk
- 🔍 Explains *why* the model predicted what it predicted, using **SHAP**
- 🖥️ Serves everything through a **FastAPI** backend and an interactive **Streamlit** dashboard

---

## 🧱 Tech Stack

| Layer | Technology |
|---|---|
| Data Source | Kaggle M5 Forecasting — Accuracy (Walmart retail sales) |
| Synthetic Data | Faker (suppliers, warehouses, inventory) |
| Data Processing | Pandas, NumPy |
| ML Model | CatBoost Regressor, tuned with Optuna (Bayesian optimization) |
| Explainability | SHAP |
| Backend API | FastAPI |
| Dashboard | Streamlit + Plotly |
| Model Tracking | MLflow *(future scope)* |

---

## 🗂️ Project Structure

```
supply_chain_dashboard/
│
├── backend/
│   ├── main.py                    # FastAPI app entry point
│   ├── models.py                  # Pydantic request/response schemas
│   ├── routers/
│   │   ├── forecast.py            # /forecast endpoints
│   │   ├── inventory.py           # /inventory endpoints
│   │   ├── risk.py                # /risk endpoints
│   │   └── shap_explain.py        # /shap endpoints
│   └── utils/
│       └── data_loader.py         # Loads model + data once at startup
│
├── frontend/
│   ├── app.py                     # Streamlit landing page
│   └── pages/
│       ├── 1_Forecast.py
│       ├── 2_Inventory.py
│       ├── 3_Risk.py
│       ├── 4_SHAP_Explainability.py
│       └── 5_Procurement.py
│
├── data/
│   ├── Master_final_dataset.csv
│   ├── inventory_final_recommendations.csv
│   ├── risk_final_summary.csv
│   ├── shap_values.npy
│   ├── shap_explainer.pkl
│   └── X_test_for_shap.csv
│
├── models/
│   └── catboost_final_tuned.cbm
│
└── requirements.txt
```

---

## 🔄 Project Phases

1. **Data Collection** — M5 dataset (Kaggle) + synthetic supplier/warehouse/inventory data (Faker)
2. **Data Cleaning** — missing values, duplicates, outlier capping, data type fixes
3. **Exploratory Data Analysis** — sales trends, seasonality, category/regional performance
4. **Feature Engineering** — lag features, rolling statistics, demand volatility
5. **Product & Warehouse Segmentation** — ABC analysis, K-Means clustering, fast/slow movers
6. **Demand Forecasting** — Linear Regression, Random Forest, XGBoost, LightGBM, CatBoost, ARIMA, SARIMA, Prophet
7. **Model Evaluation & Selection** — RMSE/MAE/R² comparison, Optuna hyperparameter tuning, time series cross-validation → **CatBoost selected as best performer**
8. **Inventory Optimization** — Reorder Point, Safety Stock, Economic Order Quantity (EOQ)
9. **Supply Chain Risk Detection** — stockout risk, overstock risk, supplier delay risk, demand anomaly detection
10. **Scenario Simulation** — supplier failure, price change, holiday surge, new product launch, transport delay
11. **Explainable AI** — SHAP feature attribution for individual predictions
12. **Dashboard** — FastAPI backend + Streamlit multi-page frontend

---

## ⚙️ Setup Instructions

### 1. Clone/Download the project and install dependencies

```bash
pip install -r requirements.txt
```

**requirements.txt** should include:
```
fastapi
uvicorn
streamlit
pandas
numpy
catboost
shap
plotly
requests
pydantic
```

### 2. Start the FastAPI backend

```bash
uvicorn backend.main:app --reload --port 8000
```

Verify it's running: open `http://127.0.0.1:8000` in your browser — you should see:
```json
{"message": "Supply Chain Intelligence API is running"}
```

Interactive API docs: `http://127.0.0.1:8000/docs`

### 3. Start the Streamlit dashboard (in a separate terminal)

```bash
cd frontend
streamlit run app.py
```

Open the URL Streamlit prints (usually `http://localhost:8501`).

---

## 📊 Dashboard Modules

| Page | Description |
|---|---|
| **Forecast** | Select a product + store, view historical demand trend and key demand metrics |
| **Inventory** | Reorder point, safety stock, and EOQ per SKU; items currently needing reorder |
| **Risk** | Stockout risk, overstock risk, and slow-moving inventory distribution across the network |
| **SHAP Explainability** | Feature-level explanation for why the model predicted a given demand value |
| **Procurement** | Prioritized purchase order recommendations (urgent vs. normal) |

---

## 📈 Key Results

- Best-performing model: **CatBoost Regressor** (after Optuna hyperparameter tuning)
- Evaluation metrics: RMSE, MAE, R² (time-series cross-validated, not random split, to avoid data leakage)
- Top demand drivers identified via SHAP: recent sales trend (lag features), price, SNAP benefit days, seasonality

---

## 🚀 Future Scope

- Scale from sample (10–100 products) to the full M5 catalog (30,490 products)
- Replace synthetic supplier/warehouse data with real operational data
- Add MLflow experiment tracking and automated retraining
- Migrate from CSV storage to PostgreSQL for production use
- Deploy backend + dashboard to cloud (e.g., Render, AWS, Azure)

---

## 👤 Author

Built as a hands-on Data Science / ML Engineering portfolio project covering the full lifecycle: data engineering, feature engineering, model training & evaluation, inventory optimization, explainability, and full-stack deployment (FastAPI + Streamlit).
