
import csv
from pathlib import Path

from TP_Chinook.database import engine, Base
from TP_Chinook import models

# Dossier contenant les fichiers CSV
DATA_DIR = Path(__file__).parent / "data"

# Correspondance fichiers CSV / tables SQL
FILES = {
    "artists.csv": "artists",
    "albums.csv": "albums",
    "genres.csv": "genres",
    "tracks.csv": "tracks",
    "playlists.csv": "playlists",
    "playlist_track.csv": "playlist_track",
    "invoice_line.csv": "invoice_line",
}

# Recréer les tables proprement
Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

# Importer les données
with engine.begin() as connection:

    for filename, table_name in FILES.items():

        file_path = DATA_DIR / filename
        table = Base.metadata.tables[table_name]

        with open(file_path, encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            rows = [
                {
                    key: value
                    for key, value in row.items()
                    if key in table.columns
                }
                for row in reader
            ]

        if rows:
            connection.execute(table.insert(), rows)

        print(f"{table_name} : {len(rows)} lignes importées")

print("Importation terminée !")
