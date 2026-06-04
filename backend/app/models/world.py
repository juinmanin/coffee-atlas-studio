from datetime import datetime

from sqlalchemy import Column, DateTime, String, Text
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import relationship

from app.database import Base


class World(Base):
    __tablename__ = "worlds"

    world_id = Column(String(50), primary_key=True)
    title = Column(String(255), nullable=False)
    premise = Column(Text)
    permanent_rules = Column(ARRAY(Text))
    prohibited_motifs = Column(ARRAY(Text))
    canon_version = Column(String(20), default="1.0.0")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    characters = relationship("Character", back_populates="world", cascade="all, delete-orphan")
    episodes = relationship("Episode", back_populates="world", cascade="all, delete-orphan")
