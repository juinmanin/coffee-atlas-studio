import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.world import World
from app.schemas.world import WorldCreate, WorldRead, WorldUpdate

router = APIRouter(prefix="/api/v1/worlds", tags=["worlds"])


@router.get("", response_model=list[WorldRead])
def list_worlds(db: Session = Depends(get_db)):
    return db.query(World).all()


@router.post("", response_model=WorldRead)
def create_world(payload: WorldCreate, db: Session = Depends(get_db)):
    world = World(world_id=str(uuid.uuid4()), **payload.model_dump())
    db.add(world)
    db.commit()
    db.refresh(world)
    return world


@router.get("/{world_id}", response_model=WorldRead)
def get_world(world_id: str, db: Session = Depends(get_db)):
    world = db.get(World, world_id)
    if not world:
        raise HTTPException(status_code=404, detail="World not found")
    return world


@router.put("/{world_id}", response_model=WorldRead)
def update_world(world_id: str, payload: WorldUpdate, db: Session = Depends(get_db)):
    world = db.get(World, world_id)
    if not world:
        raise HTTPException(status_code=404, detail="World not found")
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(world, key, value)
    db.commit()
    db.refresh(world)
    return world


@router.delete("/{world_id}")
def delete_world(world_id: str, db: Session = Depends(get_db)):
    world = db.get(World, world_id)
    if not world:
        raise HTTPException(status_code=404, detail="World not found")
    db.delete(world)
    db.commit()
    return {"deleted": True}
