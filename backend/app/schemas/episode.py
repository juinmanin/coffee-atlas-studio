from datetime import datetime

from pydantic import BaseModel, Field


class YouTubeChapter(BaseModel):
    timestamp: str
    title: str


class YouTubePackage(BaseModel):
    title: str
    description_ko: str
    description_en: str
    tags: list[str] = Field(default_factory=list)
    chapters: list[YouTubeChapter] = Field(default_factory=list)


class EpisodeBase(BaseModel):
    album_id: str | None = None
    track_no: int | None = None
    title_ko: str
    title_en: str | None = None
    world_id: str
    story_ko: str | None = None
    emotion_breakdown: dict = Field(default_factory=dict)
    music_design: dict = Field(default_factory=dict)
    flow_music_prompt: str | None = None
    flow_video_prompt: str | None = None
    image_prompts: list[str] = Field(default_factory=list)
    youtube_package: YouTubePackage | dict | None = None
    ai_attribution: dict = Field(default_factory=dict)
    human_contribution_log: list[str] = Field(default_factory=list)
    risk_flags: list[str] = Field(default_factory=list)
    status: str = "DRAFT"


class EpisodeCreate(EpisodeBase):
    episode_id: str


class EpisodeUpdate(BaseModel):
    album_id: str | None = None
    track_no: int | None = None
    title_ko: str | None = None
    title_en: str | None = None
    story_ko: str | None = None
    emotion_breakdown: dict | None = None
    music_design: dict | None = None
    flow_music_prompt: str | None = None
    flow_video_prompt: str | None = None
    image_prompts: list[str] | None = None
    youtube_package: YouTubePackage | dict | None = None
    ai_attribution: dict | None = None
    human_contribution_log: list[str] | None = None
    risk_flags: list[str] | None = None
    status: str | None = None


class EpisodeRead(EpisodeBase):
    episode_id: str
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = {"from_attributes": True}


class EpisodeGenerateRequest(BaseModel):
    world_id: str
    character_ids: list[str] = Field(default_factory=list)
    album_id: str | None = None


class QAItem(BaseModel):
    status: str
    message: str


class QAResult(BaseModel):
    overall: str
    checks: dict[str, QAItem]


class EpisodeApproveResponse(BaseModel):
    episode_id: str
    status: str
