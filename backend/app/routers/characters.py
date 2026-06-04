from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.character import Character
from app.models.world import World
from app.schemas.character import CharacterCreate, CharacterRead, CharacterUpdate

router = APIRouter(prefix="/api/v1/characters", tags=["characters"])


@router.get("", response_model=list[CharacterRead])
def list_characters(world_id: str | None = Query(default=None), db: Session = Depends(get_db)):
    query = db.query(Character)
    if world_id:
        query = query.filter(Character.world_id == world_id)
    return query.all()


@router.post("", response_model=CharacterRead)
def create_character(payload: CharacterCreate, db: Session = Depends(get_db)):
    if not db.get(World, payload.world_id):
        raise HTTPException(status_code=404, detail="World not found")
    character = Character(**payload.model_dump())
    db.add(character)
    db.commit()
    db.refresh(character)
    return character


@router.get("/{char_id}", response_model=CharacterRead)
def get_character(char_id: str, db: Session = Depends(get_db)):
    character = db.get(Character, char_id)
    if not character:
        raise HTTPException(status_code=404, detail="Character not found")
    return character


@router.put("/{char_id}", response_model=CharacterRead)
def update_character(char_id: str, payload: CharacterUpdate, db: Session = Depends(get_db)):
    character = db.get(Character, char_id)
    if not character:
        raise HTTPException(status_code=404, detail="Character not found")
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(character, key, value)
    db.commit()
    db.refresh(character)
    return character


@router.delete("/{char_id}")
def delete_character(char_id: str, db: Session = Depends(get_db)):
    character = db.get(Character, char_id)
    if not character:
        raise HTTPException(status_code=404, detail="Character not found")
    db.delete(character)
    db.commit()
    return {"deleted": True}
