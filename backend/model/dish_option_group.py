from sqlalchemy import Column, BigInteger

from core.db import Base


class DishOptionGroup(Base):
    __tablename__ = 'dish_option_group'
    dish_id = Column(BigInteger, primary_key=True)
    group_id = Column(BigInteger, primary_key=True)