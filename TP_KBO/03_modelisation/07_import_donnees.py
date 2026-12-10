from pathlib import Path
import pandas as pd
from sqlalchemy import text
from modelisation import engine, RACINE
        

# Chemin vers les fichiers CSV
DOSSIER = RACINE / "data_echantillon"

# Connexion à la base SQLite existante
if not (RACINE / "kbo.db").is_file():
    raise FileNotFoundError("Exécutez modelisation.py avant l’importation.")
# Tables restant à remplir
# Liste des tables à remplir
tables = [
    "enterprise",
    "establishment",
    "denomination",
    "address",
    "activity",
    "contact",
    "code"
]


# Importation par lots
for table in tables:

    total = 0

    with engine.begin() as connexion:

        nombre = connexion.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        ).scalar()

        if nombre > 0:
            print(f"{table} : déjà remplie")
            continue

        for lot in pd.read_csv(
            DOSSIER / f"{table}.csv",
            dtype=str,
            keep_default_na=False,
            chunksize=5000
        ):

            lot.to_sql(
                table,
                connexion,
                if_exists="append",
                index=False
            )

            total += len(lot)

    print(f"{table} : {total} lignes importées")