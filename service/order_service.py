from repository.order_repository import OrderRepository
from util.schema import OrderResponse, OrderCreate, OrderUpdate, OrderPatch
from models.order_model import Order_Class
from fastapi import HTTPException

class OrderService:
    def __init__(self):
        self.repository = OrderRepository()

    def get_orders(self):
        orders =self.repository.get_all_orders()
        order_list=[]
        for order in orders:
            order_list.append(OrderResponse.model_validate(order))
        return order_list

    def create_order(self, order_payload: OrderCreate):
        new_order = Order_Class(
            order_no=order_payload.order_no,
            order_date=order_payload.order_date,
            order_type=order_payload.order_type,
            order_amount=order_payload.order_amount,
            order_status=order_payload.order_status
        )
        self.repository.add_order(new_order)

    def get_order_by_id(self, order_id: int):
        order = self.repository.get_order_by_id(order_id)

        if not order:
            from fastapi import HTTPException

            raise HTTPException(
                status_code=404,
                detail="Order not found"
            )

        return OrderResponse.model_validate(order)

    def update_order(self, order_id: int, order_data: OrderUpdate):
        updated_order = self.repository.update_order(order_id, order_data)

        if not updated_order:
            raise HTTPException(
                status_code=404,
                detail="Order not found"
            )
        return OrderResponse.model_validate(updated_order)

    def patch_order(self, order_id: int, order_data: OrderPatch):
        existing_order = self.repository.get_order_by_id(order_id)

        if not existing_order:
            raise HTTPException(
                status_code=404,
                detail="Order not found"
            )

        update_data = order_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():

            if key == "order_date" and value is not None:
                value = str(value)

            setattr(existing_order, key, value)

        updated_order = self.repository.patch_order(existing_order)

        return OrderResponse.model_validate(updated_order)

    def delete_order(self, order_id: int):
        existing_order = self.repository.get_order_by_id(order_id)

        if not existing_order:
            raise HTTPException(
                status_code=404,
                detail="Order not found"
            )

        self.repository.delete_order(existing_order)

        return {"message": "Order deleted successfully", "order_id": order_id}

