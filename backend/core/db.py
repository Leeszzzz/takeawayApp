from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy_serializer import SerializerMixin

SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:123123123@127.0.0.1:3306/takeaway_db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase,SerializerMixin):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()