from fastapi import APIRouter
from backend.utils.data_loader import INVENTORY_DF

router = APIRouter(prefix="/inventory", tags=["Inventory"])

@router.get("/all")
def get_all_inventory():
    return INVENTORY_DF.to_dict(orient='records')

@router.get("/reorder-needed")
def get_reorder_needed():
    if 'needs_reorder' in INVENTORY_DF.columns:
        result = INVENTORY_DF[INVENTORY_DF['needs_reorder']==True]
        return result.to_dict(orient='records')
    return []

@router.get("/summary")
def get_inventory_summary():
    return {
        "total_items": len(INVENTORY_DF),
        "needs_reorder": int(INVENTORY_DF['needs_reorder'].sum()) if 'needs_reorder' in INVENTORY_DF.columns else 0,
        "avg_stock": float(INVENTORY_DF['stock_on_hand'].mean()),
        "avg_eoq": float(INVENTORY_DF['EOQ'].mean()) if 'EOQ' in INVENTORY_DF.columns else 0
    }