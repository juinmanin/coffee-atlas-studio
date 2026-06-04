from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import ARRAY, JSONB
from sqlalchemy.orm import relationship

from app.database import Base


class Character(Base):
    __tablename__ = "characters"

    char_id = Column(String(50), primary_key=True)
    world_id = Column(String(50), ForeignKey("worlds.world_id"), nullable=False)
    display_name_ko = Column(String(100))
    display_name_en = Column(String(100))
    visual_anchors = Column(ARRAY(Text))
    emotional_core = Column(JSONB)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    world = relationship("World", back_populates="characters")
