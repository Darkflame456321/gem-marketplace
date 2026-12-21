from sqlalchemy import Column, Integer, String, Float
from app.database import Base


class Gem(Base):
    __tablename__ = "gems"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    price = Column(Float, nullable=False)
    description = Column(String(1000), nullable=True)
    color = Column(String(100), nullable=True)
    mohs = Column(Float, nullable=True)
    carat = Column(Float, nullable=True)