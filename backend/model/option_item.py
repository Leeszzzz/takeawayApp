from sqlalchemy import Column, BigInteger, String, DECIMAL, Integer

from core.db import Base


class OptionItem(Base):
    __tablename__ = 'option_item'
    id = Column(BigInteger, primary_key=True)
    group_id = Column(BigInteger)
    name = Column(String(20))
    price_delta = Column(DECIMAL(10,2),default=0)
    selected = Column(Integer,default=0)