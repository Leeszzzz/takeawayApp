from sqlalchemy import Column, Integer, String, DECIMAL
from core.db import Base

class User(Base):
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True ,autoincrement=True)
    code = Column(String(20))
    name = Column(String(20))
    address = Column(String(20))
    phone = Column(String(20))
    avatar = Column(String(200))