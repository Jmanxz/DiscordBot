
from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    UniqueConstraint
)
from sqlalchemy.orm import relationship

from api.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    discord_id = Column(String, unique=True, nullable=False, index=True)
    username = Column(String, nullable=False)

    playlists = relationship(
        "Playlist",
        back_populates="owner",
        cascade="all, delete-orphan"
    )


class Playlist(Base):
    __tablename__ = "playlists"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    owner = relationship("User", back_populates="playlists")

    tracks = relationship(
        "Track",
        back_populates="playlist",
        cascade="all, delete-orphan",
        order_by="Track.id"
    )

    __table_args__ = (
        UniqueConstraint("user_id", "name", name="unique_user_playlist"),
    )


class Track(Base):
    __tablename__ = "tracks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    artist = Column(String, nullable=True)
    url = Column(String, nullable=False)

    playlist_id = Column(
        Integer,
        ForeignKey("playlists.id"),
        nullable=False
    )

    playlist = relationship("Playlist", back_populates="tracks")
