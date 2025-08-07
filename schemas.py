from pydantic import BaseModel
from typing import List
class SalesData(BaseModel):
    product_id: str
    data : str
    market_trend_index: float
    price: float
class InventoryData(BaseModel):
    product_id:str
    current_stock : int
    warehouse :str