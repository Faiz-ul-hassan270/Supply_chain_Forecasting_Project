from pydantic import BaseModel
from typing import Optional, List

class ForecastResponse(BaseModel):
    item_id: str
    store_id: str
    avg_daily_demand: float
    demand_volatility: float
    peak_demand: float
    total_units_sold: float
    dates: List[str]
    values: List[float]

class InventoryItem(BaseModel):
    item_id: str
    store_id: str
    stock_on_hand: float
    reorder_point: Optional[float] = None
    safety_stock: Optional[float] = None
    EOQ: Optional[float] = None

class RiskItem(BaseModel):
    item_id: str
    store_id: str
    stockout_risk_level: str
    overstock_risk_level: str