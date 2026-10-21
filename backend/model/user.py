from sqlalchemy import Column, Integer, String, DECIMAL
from core.db import Base


class User(Base):
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(String(20))
    name = Column(String(20))
    address = Column(String(20))
    phone = Column(String(20), unique=True, nullable=False)
    avatar = Column(String(200))
    password_hash = Column(String(100), nullable=False)
    # 序列化 to_dict 时忽略 password_hash 字段
    serialize_rules = ('-password_hash',)
