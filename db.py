from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

#DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/demo_db"
DATABASE_URL = "postgresql+psycopg2://demo_063m_user:ID7hEjXg2obQdRlMQC9b224SpPMyZIoq@dpg-dc4n5lff3r2c73c1b8pg-a.oregon-postgres.render.com/demo_063m"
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