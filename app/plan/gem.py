from pydantic import BaseModel
from typing import Optional


class GemCreate(BaseModel):
    title: str
    price: float
    description: Optional[str] = None
    color: Optional[str] = None
    mohs: Optional[float] = None
    carat: Optional[float] = None


class GemUpdate(BaseModel):
    title: Optional[str] = None
    price: Optional[float] = None
    description: Optional[str] = None
    color: Optional[str] = None
    mohs: Optional[float] = None
    carat: Optional[float] = None


class Gem(BaseModel):
    id: int
    title: str
    price: float
    description: Optional[str] = None
    color: Optional[str] = None
    mohs: Optional[float] = None
    carat: Optional[float] = None