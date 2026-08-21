import pymysql
from pymysql.cursors import DictCursor
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:123123123@127.0.0.1:3306/takeaway_db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

    # return pymysql.connect(
    #     host='localhost',
    #     port=3306,
    #     user='root',
    #     password='123123123',
    #     database='takeaway_db',
    #     cursorclass=DictCursor
    # )