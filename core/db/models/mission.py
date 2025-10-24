from sqlalchemy import Column, Integer, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from core.db.connection import Base

class Mission(Base):
    __tablename__ = "missions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    cat_id = Column(Integer, ForeignKey("cats.id"), nullable=True)  # может быть None
    completed = Column(Boolean, default=False)

    cat = relationship("Cat", backref="missions")
    targets = relationship("Target", cascade="all, delete-orphan", back_populates="mission")
