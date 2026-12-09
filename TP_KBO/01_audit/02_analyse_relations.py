
import pandas as pd
from pathlib import Path

DOSSIER = Path(".")
TAILLE_LOT = 50000

# Fichier : colonne identifiante candidate
tables = {
    "enterprise.csv": "EnterpriseNumber",
    "establishment.csv": "EstablishmentNumber",
    "branch.csv": "Id"
}

def analyser_cle(fichier, colonne):
    chemin = DOSSIER / fichier

    identifiants = set()
    doublons = set()
    lignes = 0
    valeurs_vides = 0

    print(f"\n--- Analyse : {fichier} ---")

    for lot in pd.read_csv(
        chemin,
        sep=",",
        dtype=str,
        chunksize=TAILLE_LOT
    ):
        lignes += len(lot)

        valeurs = lot[colonne]
        valeurs_vides += valeurs.isna().sum()

        for valeur in valeurs.dropna():
            if valeur in identifiants:
                doublons.add(valeur)
            else:
                identifiants.add(valeur)

    print("Nombre de lignes :", lignes)
    print("Identifiants uniques :", len(identifiants))
    print("Valeurs manquantes :", valeurs_vides)
    print("Identifiants en doublon :", len(doublons))

    if not doublons and valeurs_vides == 0:
        print("Clé candidate : OK")
    else:
        print("Clé candidate : A VERIFIER")


for fichier, colonne in tables.items():
    analyser_cle(fichier, colonne)

print("\nAUDIT TERMINE")
