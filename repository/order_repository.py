from db import SessionLocal
from models.order_model import Order_Class
from util.schema import OrderUpdate

class OrderRepository:
    def __init__(self):
        self.connection = SessionLocal()

    def get_all_orders(self):
        return self.connection.query(Order_Class).all()

    def add_order(self, order: Order_Class):
        self.connection.add(order)
        self.connection.commit()

    def get_order_by_id(self, order_id: int):
        return self.connection.query(Order_Class).filter(Order_Class.id == order_id).first()

    def update_order(self, order_id: int, order_data: OrderUpdate):
        existing_order = self.connection.query(Order_Class).filter(Order_Class.id == order_id).first()

        if not existing_order:
            return None

        existing_order.order_no = order_data.order_no
        existing_order.order_date = order_data.order_date
        existing_order.order_type = order_data.order_type
        existing_order.order_amount = order_data.order_amount
        existing_order.order_status = order_data.order_status

        self.connection.commit()
        self.connection.refresh(existing_order)

        return existing_order

    def patch_order(self, order):
        self.connection.commit()
        self.connection.refresh(order)

        return order

    def delete_order(self, order):
        self.connection.delete(order)
        self.connection.commit()