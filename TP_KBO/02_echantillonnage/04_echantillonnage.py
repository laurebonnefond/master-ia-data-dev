
import pandas as pd
from pathlib import Path
from shutil import copy2

# Dossier contenant les données
DOSSIER = Path(__file__).resolve().parents[1]

# Dossier qui contiendra les fichiers de l'échantillon
DOSSIER_SORTIE = DOSSIER / "data_echantillon"

# Création du dossier s'il n'existe pas
DOSSIER_SORTIE.mkdir(exist_ok=True)

# Nombre d'entreprises souhaitées
TAILLE_ECHANTILLON = 20_000


# Charger les entreprises
entreprises = pd.read_csv(
    DOSSIER / "enterprise.csv",
    sep=",",
    dtype=str
)

# Sélectionner 20 000 entreprises
echantillon = entreprises.head(TAILLE_ECHANTILLON)

# Récupérer leurs identifiants
cles_entreprises = set(
    echantillon["EnterpriseNumber"].dropna()
)

print("Entreprises sélectionnées :", len(cles_entreprises))

# Enregistrer les entreprises sélectionnées
echantillon.to_csv(
    DOSSIER_SORTIE / "enterprise.csv",
    index=False
)


# Fonction pour filtrer les fichiers associés
def filtrer_fichier(nom_fichier, colonne_cle):

    chemin_source = DOSSIER / nom_fichier
    chemin_sortie = DOSSIER_SORTIE / nom_fichier

    total = 0
    premier_lot = True

    # Lecture par lots de 100 000 lignes
    for lot in pd.read_csv(
        chemin_source,
        sep=",",
        dtype=str,
        chunksize=100_000
    ):

        # Garder uniquement les lignes liées aux entreprises sélectionnées
        resultat = lot[
            lot[colonne_cle].isin(cles_entreprises)
        ]

        total += len(resultat)

        # Écriture progressive dans le fichier de sortie
        resultat.to_csv(
            chemin_sortie,
            index=False,
            mode="w" if premier_lot else "a",
            header=premier_lot
        )

        premier_lot = False

    print(f"{nom_fichier} : {total} lignes conservées")


# Fichiers et colonnes permettant les correspondances
fichiers_a_filtrer = {
    "establishment.csv": "EnterpriseNumber",
    "denomination.csv": "EntityNumber",
    "address.csv": "EntityNumber",
    "activity.csv": "EntityNumber",
    "contact.csv": "EntityNumber"
}

for fichier, colonne in fichiers_a_filtrer.items():
    filtrer_fichier(fichier, colonne)

# Le dictionnaire des codes est conservé intégralement.
copy2(DOSSIER / "code.csv", DOSSIER_SORTIE / "code.csv")
