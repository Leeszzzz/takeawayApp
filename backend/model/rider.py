from sqlalchemy import Column, Integer, String, DECIMAL
from core.db import Base


class Rider(Base):
    __tablename__ = 'rider'
    id = Column(Integer, primary_key=True, autoincrement=True)
    phone = Column(String(20), unique=True, nullable=False)
    password_hash = Column(String(100), nullable=False)
    name = Column(String(20))
    address = Column(String(20))
    avatar = Column(String(200))
    # 序列化 to_dict 时忽略 password_hash 字段
    serialize_rules = ('-password_hash',)
