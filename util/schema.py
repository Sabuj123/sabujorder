from datetime import date
from typing import Optional

from pydantic import BaseModel, Field


class OrderCreate(BaseModel):
    order_no: int
    order_date: date
    order_type: str
    order_amount: int = Field(gt=0)
    order_status: str = Field(default="Pending")


class OrderUpdate(BaseModel):
    order_no: int
    order_date: date
    order_type: str
    order_amount: int = Field(gt=0)
    order_status: str


class OrderPatch(BaseModel):
    order_no: Optional[int] = None
    order_date: Optional[date] = None
    order_type: Optional[str] = None
    order_amount: Optional[int] = Field(default=None, gt=0)
    order_status: Optional[str] = None


class OrderResponse(BaseModel):
    id: int
    order_no: int
    order_date: date
    order_type: str
    order_amount: int
    order_status: str

    model_config = {"from_attributes": True}