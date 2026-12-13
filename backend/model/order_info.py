from sqlalchemy import Column, BigInteger, Integer, String, DECIMAL
from sqlalchemy.dialects.mysql import TINYINT
from core.db import Base

class OrderInfo(Base):
    __tablename__ = 'order_info'
    id = Column(Integer, primary_key=True, autoincrement=True)
    # status 0:已取消 1:已创建未提交 2:创建且已提交
    status = Column(TINYINT, default=1)
    user_id = Column(BigInteger)
    merchant_id = Column(BigInteger)
    price_sum = Column(DECIMAL(10, 2), default=0.00,nullable=True)
    create_time = Column(BigInteger, nullable=True)
    submit_time = Column(BigInteger, nullable=True)
    rider_id = Column(BigInteger, nullable=True)
