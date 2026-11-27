from fastapi import FastAPI
from routers.orders_controller import router as order_router
from db import base, engine

app = FastAPI(title="Order Project API")
base.metadata.create_all(engine)
app.include_router(order_router)

# @app.get("/")
# def home():
#     return {"message": "Order API is running"}