from sqlalchemy import Column, Integer, BigInteger, DECIMAL, String
from core.db import Base

class OrderItem(Base):
    __tablename__ = 'order_item'
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    order_id = Column(BigInteger)
    dish_id = Column(BigInteger)
    dish_name = Column(String(20),nullable=True)
    dish_price = Column(DECIMAL(10,2),nullable=True)
    number = Column(Integer)
