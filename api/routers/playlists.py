
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from api.database import get_db
from api import models, schemas

router = APIRouter(
    prefix="/playlists",
    tags=["Playlists"]
)


# CREATE PLAYLIST
@router.post("/", response_model=schemas.PlaylistResponse,
             status_code=status.HTTP_201_CREATED)
def create_playlist(
    playlist: schemas.PlaylistCreate,
    db: Session = Depends(get_db)
):
    # Find or create the Discord user
    user = db.query(models.User).filter(
        models.User.discord_id == playlist.discord_id
    ).first()

    if not user:
        user = models.User(
            discord_id=playlist.discord_id,
            username=playlist.username
        )
        db.add(user)
        db.flush()
    else:
        user.username = playlist.username

    # Create playlist
    new_playlist = models.Playlist(
        name=playlist.name,
        user_id=user.id
    )

    db.add(new_playlist)
    db.commit()
    db.refresh(new_playlist)

    return new_playlist


# READ ALL PLAYLISTS
@router.get("/", response_model=list[schemas.PlaylistResponse])
def get_playlists(db: Session = Depends(get_db)):
    return db.query(models.Playlist).all()


# READ ONE PLAYLIST
@router.get("/{playlist_id}",
            response_model=schemas.PlaylistResponse)
def get_playlist(playlist_id: int, db: Session = Depends(get_db)):
    playlist = db.query(models.Playlist).filter(
        models.Playlist.id == playlist_id
    ).first()

    if not playlist:
        raise HTTPException(status_code=404, detail="Playlist not found")

    return playlist


# UPDATE PLAYLIST
@router.put("/{playlist_id}",
            response_model=schemas.PlaylistResponse)
def update_playlist(
    playlist_id: int,
    updated: schemas.PlaylistUpdate,
    db: Session = Depends(get_db)
):
    playlist = db.query(models.Playlist).filter(
        models.Playlist.id == playlist_id
    ).first()

    if not playlist:
        raise HTTPException(status_code=404, detail="Playlist not found")

    playlist.name = updated.name

    db.commit()
    db.refresh(playlist)

    return playlist


# DELETE PLAYLIST
@router.delete("/{playlist_id}")
def delete_playlist(playlist_id: int, db: Session = Depends(get_db)):
    playlist = db.query(models.Playlist).filter(
        models.Playlist.id == playlist_id
    ).first()

    if not playlist:
        raise HTTPException(status_code=404, detail="Playlist not found")

    db.delete(playlist)
    db.commit()

    return {"message": "Playlist deleted successfully"}


# ADD TRACK TO PLAYLIST
@router.post("/{playlist_id}/tracks",
             response_model=schemas.TrackResponse,
             status_code=status.HTTP_201_CREATED)
def add_track(
    playlist_id: int,
    track: schemas.TrackCreate,
    db: Session = Depends(get_db)
):
    playlist = db.query(models.Playlist).filter(
        models.Playlist.id == playlist_id
    ).first()

    if not playlist:
        raise HTTPException(status_code=404, detail="Playlist not found")

    new_track = models.Track(
        title=track.title,
        artist=track.artist,
        url=track.url,
        playlist_id=playlist_id
    )

    db.add(new_track)
    db.commit()
    db.refresh(new_track)

    return new_track


# UPDATE TRACK
@router.put("/tracks/{track_id}",
            response_model=schemas.TrackResponse)
def update_track(
    track_id: int,
    updated: schemas.TrackUpdate,
    db: Session = Depends(get_db)
):
    track = db.query(models.Track).filter(
        models.Track.id == track_id
    ).first()

    if not track:
        raise HTTPException(status_code=404, detail="Track not found")

    for field, value in updated.model_dump(exclude_unset=True).items():
        setattr(track, field, value)

    db.commit()
    db.refresh(track)

    return track


# DELETE TRACK
@router.delete("/tracks/{track_id}")
def delete_track(track_id: int, db: Session = Depends(get_db)):
    track = db.query(models.Track).filter(
        models.Track.id == track_id
    ).first()

    if not track:
        raise HTTPException(status_code=404, detail="Track not found")

    db.delete(track)
    db.commit()

    return {"message": "Track deleted successfully"}
