from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from db import SessionLocal
from models.order_model import Order_Class
from util.schema import OrderCreate, OrderUpdate, OrderPatch, OrderResponse
from service.order_service import OrderService

router = APIRouter(prefix="/orders", tags=["Orders"])

# 1. Get All Orders (GET)
@router.get("", status_code= status.HTTP_200_OK)
def get_all_orders():
    service = OrderService()
    return service.get_orders()

# 2. Create Order (POST)
@router.post("", status_code=status.HTTP_201_CREATED)
def add_order(order_payload : OrderCreate):
    service = OrderService()
    service.create_order(order_payload)

# 3. Get Single Order (GET by ID)
@router.get("/{order_id}", status_code=status.HTTP_200_OK)
def get_single_order(order_id: int):
    service = OrderService()
    return service.get_order_by_id(order_id)

# 4. Update Full Order (PUT)
@router.put("/{order_id}", status_code=status.HTTP_200_OK)
def update_order(order_id: int, order_payload: OrderUpdate):
    service = OrderService()
    return service.update_order(order_id, order_payload)

# 5. Update Partial Order (PATCH)
@router.patch("/{order_id}", status_code=status.HTTP_200_OK)
def patch_order(order_id: int, order_payload: OrderPatch):
    service = OrderService()
    return service.patch_order(order_id, order_payload)

# 6. Delete Order (DELETE)
@router.delete("/{order_id}")
def delete_order(order_id: int):
    service = OrderService()
    return service.delete_order(order_id)