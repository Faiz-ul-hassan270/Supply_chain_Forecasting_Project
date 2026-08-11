from fastapi import APIRouter
from backend.utils.data_loader import RISK_DF

router = APIRouter(prefix="/risk", tags=["Risk"])

@router.get("/all")
def get_all_risk():
    return RISK_DF.to_dict(orient='records')

@router.get("/summary")
def get_risk_summary():
    return {
        "high_stockout": int((RISK_DF['stockout_risk_level']=='High').sum()),
        "high_overstock": int((RISK_DF['overstock_risk_level']=='High').sum()),
        "slow_moving": int(RISK_DF['is_slow_moving'].sum()) if 'is_slow_moving' in RISK_DF.columns else 0,
        "no_risk": int((RISK_DF['stockout_risk_level']=='No Risk').sum())
    }

@router.get("/stockout-distribution")
def get_stockout_distribution():
    return RISK_DF['stockout_risk_level'].value_counts().to_dict()

@router.get("/overstock-distribution")
def get_overstock_distribution():
    return RISK_DF['overstock_risk_level'].value_counts().to_dict()