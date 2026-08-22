from sqlalchemy import Column ,BigInteger,Integer ,String
from sqlalchemy.dialects.mysql import TINYINT
from core.db import Base

class Merchant(Base):
    __tablename__ = 'merchant'
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    code = Column(String(20))
    status = Column(TINYINT,default=0)
    name = Column(String(20))
    address = Column(String(50))
    phone = Column(String(20))
    avatar = Column(String(200))