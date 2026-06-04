from pydantic import BaseModel, Field


class CharacterBase(BaseModel):
    world_id: str
    display_name_ko: str | None = Field(default=None, max_length=100)
    display_name_en: str | None = Field(default=None, max_length=100)
    visual_anchors: list[str] = Field(default_factory=list)
    emotional_core: dict = Field(default_factory=dict)


class CharacterCreate(CharacterBase):
    char_id: str


class CharacterUpdate(BaseModel):
    display_name_ko: str | None = None
    display_name_en: str | None = None
    visual_anchors: list[str] | None = None
    emotional_core: dict | None = None


class CharacterRead(CharacterBase):
    char_id: str

    model_config = {"from_attributes": True}
