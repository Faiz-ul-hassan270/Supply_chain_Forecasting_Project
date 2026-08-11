import pandas as pd
import numpy as np
import pickle
from catboost import CatBoostRegressor

def load_master_data():
    return pd.read_csv('data/Master_final_dataset.csv')

def load_inventory_data():
    return pd.read_csv('data/inventory_final_recommendations.csv')

def load_risk_data():
    return pd.read_csv('data/risk_final_summary.csv')

def load_model():
    model = CatBoostRegressor()
    model.load_model('models/catboost_final_tuned.cbm')
    return model

def load_shap_data():
    shap_values = np.load('data/shap_values.npy')
    X_test_shap = pd.read_csv('data/X_test_for_shap.csv')
    with open('data/shap_explainer.pkl', 'rb') as f:
        explainer = pickle.load(f)
    return shap_values, X_test_shap, explainer

# Load once globally (startup pe)
MASTER_DF = load_master_data()
INVENTORY_DF = load_inventory_data()
RISK_DF = load_risk_data()
MODEL = load_model()
SHAP_VALUES, SHAP_X_TEST, SHAP_EXPLAINER = load_shap_data()