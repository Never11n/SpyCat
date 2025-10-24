from sqlalchemy import Column, Integer, String, Boolean, Text, ForeignKey
from sqlalchemy.orm import relationship
from core.db.connection import Base

class Target(Base):
    __tablename__ = "targets"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    country = Column(String(255), nullable=False)
    notes = Column(Text, nullable=True)
    completed = Column(Boolean, default=False)

    mission_id = Column(Integer, ForeignKey("missions.id"))
    mission = relationship("Mission", back_populates="targets")
