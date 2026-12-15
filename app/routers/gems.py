from fastapi import APIRouter, HTTPException
from typing import List
from app.plan.gem import Gem, GemCreate, GemUpdate

router = APIRouter(prefix="/api/v1/gems", tags=["gems"])

gems = {}
next_id = 1

@router.get("/", response_model=List[Gem])
def get_all_gems():
    return list(gems.values())

@router.get("/{gem_id}", response_model=Gem)
def get_gem(gem_id: int):
    if gem_id not in gems:
        raise HTTPException(status_code=404, detail="Камень не найден")
    return gems[gem_id]

@router.post("/", response_model=Gem, status_code=201)
def create_gem(data: GemCreate):
    global next_id
    gem = Gem(id=next_id, **data.model_dump())
    gems[next_id] = gem
    next_id += 1
    return gem

@router.patch("/{gem_id}", response_model=Gem)
def update_gem(gem_id: int, data: GemUpdate):
    if gem_id not in gems:
        raise HTTPException(status_code=404, detail="Камень не найден")
    old = gems[gem_id]
    updated = old.model_copy(update=data.model_dump(exclude_unset=True))
    gems[gem_id] = updated
    return updated

@router.delete("/{gem_id}", status_code=204)
def delete_gem(gem_id: int):
    if gem_id not in gems:
        raise HTTPException(status_code=404, detail="Камень не найден")
    del gems[gem_id]