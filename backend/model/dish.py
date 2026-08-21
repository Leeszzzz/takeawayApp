from sqlalchemy import Column,Integer, BigInteger, String, DECIMAL
from core.db import Base

class Dish(Base):
    __tablename__ = 'dish'
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    merchant_id = Column(BigInteger)
    name = Column(String(20))
    price = Column(DECIMAL(10,2))
    image = Column(String(200))
    info = Column(String(200))
    classification_id = Column(Integer)
    type = Column(String(20))