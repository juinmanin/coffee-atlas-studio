from datetime import datetime
import uuid

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.episode import Episode
from app.models.world import World
from app.schemas.episode import (
    EpisodeApproveResponse,
    EpisodeCreate,
    EpisodeGenerateRequest,
    EpisodeRead,
    EpisodeUpdate,
    QAResult,
)
from app.services.continuity_checker import EpisodeContinuityChecker
from app.services.llm_service import generate_episode_plan

router = APIRouter(prefix="/api/v1/episodes", tags=["episodes"])


@router.get("", response_model=list[EpisodeRead])
def list_episodes(
    world_id: str | None = Query(default=None),
    album_id: str | None = Query(default=None),
    status: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = db.query(Episode)
    if world_id:
        query = query.filter(Episode.world_id == world_id)
    if album_id:
        query = query.filter(Episode.album_id == album_id)
    if status:
        query = query.filter(Episode.status == status)
    return query.order_by(Episode.created_at.desc()).all()


@router.post("/generate", response_model=EpisodeRead)
def generate_episode(payload: EpisodeGenerateRequest, db: Session = Depends(get_db)):
    if not db.get(World, payload.world_id):
        raise HTTPException(status_code=404, detail="World not found")
    generated = generate_episode_plan(payload.world_id, payload.character_ids, db)
    episode = Episode(
        episode_id=str(uuid.uuid4()),
        world_id=payload.world_id,
        album_id=payload.album_id,
        status="DRAFT",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        **generated,
    )
    db.add(episode)
    db.commit()
    db.refresh(episode)
    return episode


@router.post("", response_model=EpisodeRead)
def create_episode(payload: EpisodeCreate, db: Session = Depends(get_db)):
    if not db.get(World, payload.world_id):
        raise HTTPException(status_code=404, detail="World not found")
    episode = Episode(**payload.model_dump())
    db.add(episode)
    db.commit()
    db.refresh(episode)
    return episode


@router.get("/{episode_id}", response_model=EpisodeRead)
def get_episode(episode_id: str, db: Session = Depends(get_db)):
    episode = db.get(Episode, episode_id)
    if not episode:
        raise HTTPException(status_code=404, detail="Episode not found")
    return episode


@router.put("/{episode_id}", response_model=EpisodeRead)
def update_episode(episode_id: str, payload: EpisodeUpdate, db: Session = Depends(get_db)):
    episode = db.get(Episode, episode_id)
    if not episode:
        raise HTTPException(status_code=404, detail="Episode not found")
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(episode, key, value)
    db.commit()
    db.refresh(episode)
    return episode


@router.post("/{episode_id}/qa", response_model=QAResult)
def run_qa(episode_id: str, db: Session = Depends(get_db)):
    result = EpisodeContinuityChecker.run_all_checks(episode_id, db)
    return result


@router.post("/{episode_id}/approve", response_model=EpisodeApproveResponse)
def approve_episode(episode_id: str, db: Session = Depends(get_db)):
    episode = db.get(Episode, episode_id)
    if not episode:
        raise HTTPException(status_code=404, detail="Episode not found")
    episode.status = "QA_PASSED"
    db.commit()
    return EpisodeApproveResponse(episode_id=episode.episode_id, status=episode.status)


@router.delete("/{episode_id}")
def delete_episode(episode_id: str, db: Session = Depends(get_db)):
    episode = db.get(Episode, episode_id)
    if not episode:
        raise HTTPException(status_code=404, detail="Episode not found")
    db.delete(episode)
    db.commit()
    return {"deleted": True}
