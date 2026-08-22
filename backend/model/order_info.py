from sqlalchemy import Column, BigInteger, Integer, String, DECIMAL
from sqlalchemy.dialects.mysql import TINYINT
from core.db import Base

class OrderInfo(Base):
    __tablename__ = 'order_info'
    id = Column(Integer, primary_key=True, autoincrement=True)
    status = Column(TINYINT, default=1)
    user_id = Column(BigInteger)
    merchant_id = Column(BigInteger)
    price_sum = Column(DECIMAL(10,2))
    create_time = Column(BigInteger)
    submit_time = Column(BigInteger)
