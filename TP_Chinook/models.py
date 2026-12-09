
from sqlalchemy import String, Integer, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from TP_Chinook.database import Base


# 1. ARTISTES
class Artist(Base):
    __tablename__ = "artists"

    artist_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(120))


# 2. ALBUMS
class Album(Base):
    __tablename__ = "albums"

    album_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(160))
    artist_id: Mapped[int] = mapped_column(ForeignKey("artists.artist_id"))


# 3. GENRES
class Genre(Base):
    __tablename__ = "genres"

    genre_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(120))


# 4. MORCEAUX
class Track(Base):
    __tablename__ = "tracks"

    track_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    album_id: Mapped[int] = mapped_column(ForeignKey("albums.album_id"))
    genre_id: Mapped[int] = mapped_column(ForeignKey("genres.genre_id"))
    composer: Mapped[str | None] = mapped_column(String(220), nullable=True)
    milliseconds: Mapped[int] = mapped_column(Integer)
    unit_price: Mapped[float] = mapped_column(Float)


# 5. PLAYLISTS
class Playlist(Base):
    __tablename__ = "playlists"

    playlist_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(120))


# 6. RELATION ENTRE PLAYLISTS ET TRACKS
class PlaylistTrack(Base):
    __tablename__ = "playlist_track"

    playlist_id: Mapped[int] = mapped_column(
        ForeignKey("playlists.playlist_id"), primary_key=True
    )
    track_id: Mapped[int] = mapped_column(
        ForeignKey("tracks.track_id"), primary_key=True
    )


# 7. LIGNES DE FACTURE
class InvoiceLine(Base):
    __tablename__ = "invoice_line"

    invoice_line_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    invoice_id: Mapped[int] = mapped_column(Integer)
    track_id: Mapped[int] = mapped_column(ForeignKey("tracks.track_id"))
    unit_price: Mapped[float] = mapped_column(Float)
    quantity: Mapped[int] = mapped_column(Integer)
