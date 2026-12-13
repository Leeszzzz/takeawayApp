from sqlalchemy import Column, Integer, BigInteger, String

from core.db import Base


class OptionGroup(Base):
    __tablename__ = "option_group"
    id = Column(BigInteger, primary_key=True)
    dish_id = Column(BigInteger)
    name = Column(String(50))
    type = Column(Integer,default=1)
    max_select = Column(Integer,default=1)
    min_select = Column(Integer,default=0)