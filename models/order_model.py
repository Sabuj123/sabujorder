from datetime import datetime
from sqlalchemy import Column, Integer, String, Date, DateTime
from db import base

class Order_Class(base):
    __tablename__ = 'order_table'

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    order_no = Column(Integer)
    order_date = Column(Date)
    order_type = Column(String(100))
    order_amount = Column(Integer)
    order_status = Column(String(100))
    created_at = Column(DateTime(timezone=True), default=lambda : datetime.now())
    updated_at = Column(DateTime(timezone=True), default=lambda : datetime.now(), onupdate=lambda : datetime.now())