
import pandas as pd
from pathlib import Path

# Dossier contenant les CSV
DOSSIER = Path(".")

fichiers = [
    "enterprise.csv",
    "establishment.csv",
    "denomination.csv",
    "address.csv",
    "activity.csv",
    "contact.csv",
    "code.csv",
    "branch.csv"
]

for nom in fichiers:
    chemin = DOSSIER / nom

    if chemin.exists():
        print(f"\n{'='*50}")
        print(f"FICHIER : {nom}")

        # Lire seulement les en-têtes
        colonnes = pd.read_csv(
            chemin,
            nrows=0,
            sep=","
        ).columns.tolist()

        print("COLONNES :", colonnes)

        # Lire seulement 5 lignes
        extrait = pd.read_csv(
            chemin,
            nrows=5,
            sep=","
        )

        print(extrait.to_string(index=False))
    else:
        print(f"\nFichier absent : {nom}")
