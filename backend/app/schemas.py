from pydantic import BaseModel
from typing import List

class VendorCreate(BaseModel):
    name: str
    contact: str
    rating: float

class ProductCreate(BaseModel):
    name: str
    sku: str
    unit_price: float
    stock: int

class Item(BaseModel):
    price: float
    qty: int

class POCreate(BaseModel):
    ref_no: str
    vendor_id: int
    items: List[Item]