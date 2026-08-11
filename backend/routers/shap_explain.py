from fastapi import APIRouter, HTTPException
from backend.utils.data_loader import SHAP_VALUES, SHAP_X_TEST, SHAP_EXPLAINER
import pandas as pd

router = APIRouter(prefix="/shap", tags=["SHAP Explainability"])

@router.get("/max-index")
def get_max_index():
    return {"max_index": len(SHAP_X_TEST) - 1}

@router.get("/explain/{index}")
def explain_prediction(index: int):
    if index < 0 or index >= len(SHAP_X_TEST):
        raise HTTPException(status_code=400, detail="Index out of range")
    
    row_shap = SHAP_VALUES[index]
    row_data = SHAP_X_TEST.iloc[index]
    
    explanation_df = pd.DataFrame({
        'feature': SHAP_X_TEST.columns,
        'value': row_data.values,
        'impact': row_shap
    }).sort_values('impact', key=abs, ascending=False)
    
    final_pred = SHAP_EXPLAINER.expected_value + row_shap.sum()
    
    return {
        "base_value": float(SHAP_EXPLAINER.expected_value),
        "final_prediction": float(final_pred),
        "explanation": explanation_df.to_dict(orient='records')
    }