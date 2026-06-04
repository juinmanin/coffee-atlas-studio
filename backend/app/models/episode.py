from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import ARRAY, JSONB
from sqlalchemy.orm import relationship

from app.database import Base


class Episode(Base):
    __tablename__ = "episodes"

    episode_id = Column(String(50), primary_key=True)
    album_id = Column(String(50))
    track_no = Column(Integer)
    title_ko = Column(String(255), nullable=False)
    title_en = Column(String(255))
    world_id = Column(String(50), ForeignKey("worlds.world_id"))
    story_ko = Column(Text)
    emotion_breakdown = Column(JSONB)
    music_design = Column(JSONB)
    flow_music_prompt = Column(Text)
    flow_video_prompt = Column(Text)
    image_prompts = Column(ARRAY(Text))
    youtube_package = Column(JSONB)
    ai_attribution = Column(JSONB)
    human_contribution_log = Column(ARRAY(Text))
    risk_flags = Column(ARRAY(Text))
    status = Column(String(20), default="DRAFT")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    world = relationship("World", back_populates="episodes")
