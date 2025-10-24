from sqlalchemy import Column, String, Integer, DECIMAL

from core.db.connection import Base

class Cat(Base):
    __tablename__ = 'cats'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    experience = Column(Integer, nullable=False, default=0)
    breed = Column(String(255), nullable=False)
    salary = Column(DECIMAL, nullable=False, default=0)