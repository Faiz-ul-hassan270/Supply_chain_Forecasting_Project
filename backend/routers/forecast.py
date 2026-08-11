from fastapi import APIRouter, HTTPException
from backend.utils.data_loader import MASTER_DF

router = APIRouter(prefix="/forecast", tags=["Forecast"])

@router.get("/products")
def get_products():
    return sorted(MASTER_DF['item_id'].unique().tolist())

@router.get("/stores/{item_id}")
def get_stores(item_id: str):
    stores = MASTER_DF[MASTER_DF['item_id']==item_id]['store_id'].unique().tolist()
    if not stores:
        raise HTTPException(status_code=404, detail="Item not found")
    return sorted(stores)

@router.get("/{item_id}/{store_id}")
def get_forecast(item_id: str, store_id: str):
    filtered = MASTER_DF[(MASTER_DF['item_id']==item_id) & (MASTER_DF['store_id']==store_id)].sort_values('date')
    
    if filtered.empty:
        raise HTTPException(status_code=404, detail="No data found for this item/store combination")
    
    return {
        "item_id": item_id,
        "store_id": store_id,
        "avg_daily_demand": float(filtered['units_sold'].mean()),
        "demand_volatility": float(filtered['units_sold'].std()),
        "peak_demand": float(filtered['units_sold'].max()),
        "total_units_sold": float(filtered['units_sold'].sum()),
        "dates": filtered['date'].astype(str).tolist(),
        "values": filtered['units_sold'].tolist()
    }