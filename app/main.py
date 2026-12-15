from fastapi import FastAPI
from app.routers import gems

app = FastAPI(title="Gem Marketplace API")

app.include_router(gems.router)