import pandas as pd
from pathlib import Path

DOSSIER = Path(".")
TAILLE_LOT = 50000

# Charger les identifiants des entreprises
entreprises = pd.read_csv(
    DOSSIER / "enterprise.csv",
    usecols=["EnterpriseNumber"],
    dtype=str
)

cles_entreprises = set(
    entreprises["EnterpriseNumber"].dropna()
)

print("Entreprises chargées :", len(cles_entreprises))

def verifier_relation(fichier, colonne):

    total = 0
    correspondances = 0
    orphelins = 0

    print(f"\nDébut du contrôle : {fichier}", flush=True)

    for numero_lot, lot in enumerate(pd.read_csv(
        DOSSIER / fichier,
        usecols=[colonne],
        dtype=str,
        chunksize=TAILLE_LOT
    ), start=1):

        identifiants = lot[colonne]

        total += len(lot)

        correspondances += identifiants.isin(
            cles_entreprises
        ).sum()

        orphelins += (
            identifiants.notna()
            & ~identifiants.isin(cles_entreprises)
        ).sum()

        print(
            f"Lot {numero_lot} : {total:,} lignes contrôlées",
            flush=True
        )

    print(f"\nFichier : {fichier}")
    print("Nombre de lignes :", total)
    print("Correspondances :", correspondances)
    print("Références orphelines :", orphelins)


verifier_relation("establishment.csv", "EnterpriseNumber")
verifier_relation("branch.csv", "EnterpriseNumber")

print("\nVERIFICATION TERMINEE")
