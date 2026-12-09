from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine

# Chemin vers les fichiers CSV
DOSSIER = Path(__file__).resolve().parent / "data_echantillon"

# Connexion à la base SQLite existante
engine = create_engine("sqlite:///kbo.db")
# Tables restant à remplir
tables = [
    "contact",
    "code"
]

# Importation par lots
for table in tables:

    total = 0

    with engine.begin() as connexion:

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