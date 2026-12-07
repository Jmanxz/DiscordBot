
from fastapi import FastAPI

from api.database import Base, engine
from api import models
from api.routers import playlists

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Discord Music Bot API",
    description="Backend API for managing music playlists.",
    version="1.0.0"
)

app.include_router(playlists.router)

@app.get("/")
def root():
    return {
        "message": "Discord Music Bot API is running!"
    }
