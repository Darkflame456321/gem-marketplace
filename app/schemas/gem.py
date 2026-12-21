from pydantic import BaseModel, Field
from typing import Optional


class GemCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    price: float = Field(..., gt=0)
    description: Optional[str] = Field(None, max_length=1000)
    color: Optional[str] = Field(None, max_length=100)
    mohs: Optional[float] = Field(None, ge=1, le=10)
    carat: Optional[float] = Field(None, gt=0)


class GemUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    price: Optional[float] = Field(None, gt=0)
    description: Optional[str] = Field(None, max_length=1000)
    color: Optional[str] = Field(None, max_length=100)
    mohs: Optional[float] = Field(None, ge=1, le=10)
    carat: Optional[float] = Field(None, gt=0)


class GemRead(BaseModel):
    id: int
    title: str
    price: float
    description: Optional[str]
    color: Optional[str]
    mohs: Optional[float]
    carat: Optional[float]

    class Config:
        from_attributes = True