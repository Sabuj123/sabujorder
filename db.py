from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

#DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/demo_db"
DATABASE_URL = "postgresql+psycopg2://test_order_user:FmdtfQvoE0cx1u5qhb22BjBuoi9cAXdm@dpg-dc4ni7ec6qcc73e9icgg-a.oregon-postgres.render.com/test_order"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
base = declarative_base()

#Database Session
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()