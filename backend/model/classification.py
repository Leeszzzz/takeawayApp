from sqlalchemy import Column, Integer, String
from core.db import Base

class Classification(Base):
    __tablename__ = 'classification'
    id = Column(Integer, primary_key=True)
    name = Column(String(20))