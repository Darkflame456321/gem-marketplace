from sqlalchemy.orm import Session
from app.models.gem import Gem
from app.schemas.gem import GemCreate, GemUpdate

def get_all_gems(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Gem).offset(skip).limit(limit).all()

def get_gem_by_id(db: Session, gem_id: int):
    return db.query(Gem).filter(Gem.id == gem_id).first()

def create_gem(db: Session, data: GemCreate):
    gem = Gem(**data.model_dump())
    db.add(gem)
    db.commit()
    db.refresh(gem)
    return gem

def update_gem(db: Session, gem_id: int, data: GemUpdate):
    gem = get_gem_by_id(db, gem_id)
    if not gem:
        return None
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(gem, key, value)
    db.commit()
    db.refresh(gem)
    return gem

def delete_gem(db: Session, gem_id: int):
    gem = get_gem_by_id(db, gem_id)
    if not gem:
        return False
    db.delete(gem)
    db.commit()
    return True