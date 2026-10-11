from sqlalchemy import Column, BigInteger, Integer, VARCHAR, String

from core.db import Base


class Chat(Base):
    __tablename__ = 'chat'
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, nullable=False)
    name = Column(String(20), nullable=False)
    archived = Column(Integer, nullable=False, default=0)
    count = Column(Integer, nullable=False, default=0)