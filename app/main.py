from fastapi import FastAPI
from app.database import engine, Base
from app.models.gem import Gem
from app.routers import gems

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Gem Marketplace API")
app.include_router(gems.router)