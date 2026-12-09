import pandas as pd
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent

fichiers = [
    "enterprise.csv",
    "establishment.csv",
    "denomination.csv",
    "address.csv",
    "activity.csv",
    "contact.csv",
    "code.csv"
]

for fichier in fichiers:
    chemin = DOSSIER / fichier

    colonnes = pd.read_csv(
        chemin,
        sep=",",
        nrows=0
    ).columns.tolist()

    print(f"\n--- {fichier} ---")
    print(colonnes)
