from sqlalchemy import select
from TP_Chinook.database import SessionLocal
from TP_Chinook.models import Artist, Track, Album
from sqlalchemy import func
from TP_Chinook.models import Genre
from TP_Chinook.models import Playlist, PlaylistTrack
from TP_Chinook.models import InvoiceLine

# EXERCICE 1 : Tous les artistes par ordre alphabétique
def exercice_1():

    with SessionLocal() as session:

        requete = select(Artist).order_by(Artist.name.asc())

        resultats = session.scalars(requete).all()

        return resultats
    

        # EXERCICE 2
def exercice_2():

    with SessionLocal() as session:

        requete = select(Artist).where(
            Artist.name.like("A%")
        )

        return session.scalars(requete).all()


# EXERCICE 3
def exercice_3():

    with SessionLocal() as session:

        requete = (
            select(Track.name, Track.milliseconds)
            .order_by(Track.milliseconds.desc())
            .limit(10)
        )

        resultats = session.execute(requete).all()

        return [
            (nom, round(duree / 60000, 2))
            for nom, duree in resultats
        ]



# EXERCICE 4
def exercice_4():

    with SessionLocal() as session:

        requete = (
            select(Genre.name, func.count(Track.track_id))
            .join(Track, Genre.genre_id == Track.genre_id)
            .group_by(Genre.name)
            .order_by(func.count(Track.track_id).desc())
        )

        return session.execute(requete).all()


# EXERCICE 5
def exercice_5():

    with SessionLocal() as session:

        requete = select(
            func.avg(Track.milliseconds)
        )

        moyenne = session.scalar(requete)

        return round(moyenne / 60000, 2)


# EXERCICE 6
def exercice_6():

    with SessionLocal() as session:

        requete = (
            select(Album)
            .join(Artist)
            .where(Artist.name == "Queen")
        )

        return session.scalars(requete).all()
    


# EXERCICE 7
def exercice_7():

    with SessionLocal() as session:

        requete = (
            select(Artist.name, func.count(Album.album_id))
            .join(Album)
            .group_by(Artist.artist_id)
            .order_by(func.count(Album.album_id).desc())
            .limit(10)
        )

        return session.execute(requete).all()

    
# EXERCICE 8
def exercice_8():

    with SessionLocal() as session:

        requete = (
            select(
                Album.title,
                func.sum(Track.milliseconds)
            )
            .join(Track)
            .group_by(Album.album_id)
            .order_by(func.sum(Track.milliseconds).desc())
            .limit(5)
        )

        resultats = session.execute(requete).all()

        return [
            (titre, round(duree / 60000, 2))
            for titre, duree in resultats
        ]




# EXERCICE 9
def exercice_9():

    with SessionLocal() as session:

        requete = (
            select(func.count(Track.track_id))
            .join(Album)
            .join(Artist)
            .where(Artist.name == "Iron Maiden")
        )

        return session.scalar(requete)


# EXERCICE 10
def exercice_10():
    with SessionLocal() as session:
        requete = (
            select(Track.name)
            .join(PlaylistTrack, PlaylistTrack.track_id == Track.track_id)
            .join(Playlist, Playlist.playlist_id == PlaylistTrack.playlist_id)
            .where(Playlist.name == "Brazilian Music")
            .order_by(Track.name)
        )
        return session.scalars(requete).all()

# EXERCICE 11
def exercice_11():
    with SessionLocal() as session:
        chiffre_affaires = InvoiceLine.unit_price * InvoiceLine.quantity

        requete = (
            select(Genre.name, func.sum(chiffre_affaires))
            .join(Track, Track.genre_id == Genre.genre_id)
            .join(InvoiceLine, InvoiceLine.track_id == Track.track_id)
            .group_by(Genre.genre_id)
            .order_by(func.sum(chiffre_affaires).desc())
            .limit(5)
        )

        return session.execute(requete).all()

# EXERCICE 12
def exercice_12():
    with SessionLocal() as session:
        chiffre_affaires = InvoiceLine.unit_price * InvoiceLine.quantity

        requete = (
            select(Artist.name, func.sum(chiffre_affaires))
            .join(Album)
            .join(Track)
            .join(InvoiceLine)
            .group_by(Artist.artist_id)
            .order_by(func.sum(chiffre_affaires).desc())
            .limit(5)
        )

        return session.execute(requete).all()

if __name__ == "__main__":

    print("\n--- EXERCICE 1 ---")
    for a in exercice_1():
        print(a.name)

    print("\n--- EXERCICE 2 ---")
    for a in exercice_2():
        print(a.name)

    print("\n--- EXERCICE 3 ---")
    for nom, minutes in exercice_3():
        print(nom, minutes, "min")

    print("\n--- EXERCICE 4 ---")
    for nom, count in exercice_4():
        print(nom, count)

    print("\n--- EXERCICE 5 ---")
    print("Moyenne des durées des pistes :", exercice_5(), "minutes")

    print("\n--- EXERCICE 6 ---")
    for album in exercice_6():
        print(album.title)

    print("\n--- EXERCICE 7 ---")
    for artist, count in exercice_7():
        print(artist, count)

    print("\n--- EXERCICE 8 ---")
    for titre, minutes in exercice_8():
        print(titre, minutes, "min")

    print("\n--- EXERCICE 9 ---")
    print("Nombre de pistes d'Iron Maiden :", exercice_9())

    print("\n--- EXERCICE 10 ---")
    for track in exercice_10():
        print(track)

    print("\n--- EXERCICE 11 ---")
    for genre, total in exercice_11():
        print(genre, total)

    print("\n--- EXERCICE 12 ---")
    for artist, total in exercice_12():
        print(artist, total)