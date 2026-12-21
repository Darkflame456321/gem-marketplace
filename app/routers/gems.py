from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import SessionLocal
from app.schemas.gem import GemCreate, GemUpdate, GemRead
from app.services import gem_service

router = APIRouter(prefix="/api/v1/gems", tags=["gems"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=List[GemRead])
def get_all(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return gem_service.get_all_gems(db, skip=skip, limit=limit)

@router.get("/{gem_id}", response_model=GemRead)
def get_one(gem_id: int, db: Session = Depends(get_db)):
    gem = gem_service.get_gem_by_id(db, gem_id)
    if not gem:
        raise HTTPException(status_code=404, detail="Камень не найден")
    return gem

@router.post("/", response_model=GemRead, status_code=201)
def create(data: GemCreate, db: Session = Depends(get_db)):
    return gem_service.create_gem(db, data)

@router.patch("/{gem_id}", response_model=GemRead)
def update(gem_id: int, data: GemUpdate, db: Session = Depends(get_db)):
    gem = gem_service.update_gem(db, gem_id, data)
    if not gem:
        raise HTTPException(status_code=404, detail="Камень не найден")
    return gem

@router.delete("/{gem_id}", status_code=204)
def delete(gem_id: int, db: Session = Depends(get_db)):
    ok = gem_service.delete_gem(db, gem_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Камень не найден")