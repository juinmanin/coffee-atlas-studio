from pydantic import BaseModel, Field


class WorldBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    premise: str | None = None
    permanent_rules: list[str] = Field(default_factory=list)
    prohibited_motifs: list[str] = Field(default_factory=list)
    canon_version: str = "1.0.0"


class WorldCreate(WorldBase):
    pass


class WorldUpdate(BaseModel):
    title: str | None = None
    premise: str | None = None
    permanent_rules: list[str] | None = None
    prohibited_motifs: list[str] | None = None
    canon_version: str | None = None


class WorldRead(WorldBase):
    world_id: str

    model_config = {"from_attributes": True}
