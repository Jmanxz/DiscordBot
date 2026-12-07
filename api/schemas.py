
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class TrackCreate(BaseModel):
    title: str
    artist: str | None = None
    url: str


class TrackUpdate(BaseModel):
    title: str | None = None
    artist: str | None = None
    url: str | None = None


class TrackResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    artist: str | None
    url: str


class PlaylistCreate(BaseModel):
    discord_id: str
    username: str
    name: str


class PlaylistUpdate(BaseModel):
    name: str


class PlaylistResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    user_id: int
    created_at: datetime
    tracks: list[TrackResponse] = []
