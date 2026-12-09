from sqlalchemy import create_engine, select, func,text
from sqlalchemy.orm import Session
import pandas as pd
from pathlib import Path

# Réutilisation des modèles existants (nom de fichier commençant par un chiffre).
from importlib.util import spec_from_file_location, module_from_spec
import sys

RACINE = Path(__file__).resolve().parents[1]
# La base utilisée par les scripts d'import est relative au dossier courant.
if not Path("kbo.db").is_file():
    raise FileNotFoundError("Placez-vous dans le dossier contenant kbo.db avant de lancer ce script.")
spec = spec_from_file_location("modelisation", RACINE / "03_modelisation" / "06_modelisation.py")
modelisation = module_from_spec(spec)
sys.modules[spec.name] = modelisation
spec.loader.exec_module(modelisation)
from modelisation import Enterprise, Address, Denomination, Contact, Establishment, Code, Activity

engine = create_engine("sqlite:///kbo.db")

def question_1():

    with Session(engine) as session:

        requete = (
            select(
                Enterprise.EnterpriseNumber,
                Denomination.Denomination,
                Address.MunicipalityFR
            )
            .join(
                Address,
                Enterprise.EnterpriseNumber == Address.EntityNumber
            )
            .join(
                Denomination,
                Enterprise.EnterpriseNumber == Denomination.EntityNumber
            )
            .where(
                Address.MunicipalityFR == "Bruxelles",
                Address.TypeOfAddress == "REGO",
                Denomination.Language == "1",
                Denomination.TypeOfDenomination == "001"
            )
        )

        resultats = session.execute(requete).all()

        (RACINE / "resultats").mkdir(exist_ok=True)

        df = pd.DataFrame(
            resultats,
            columns=["Entreprise", "Nom", "Commune"]
        )

        df.to_csv(
            RACINE / "resultats/Q1_bruxelles.csv",
            index=False,
            encoding="utf-8-sig"
        )

        print("Q1 - Nombre de résultats :", len(resultats))

def question_2():

    with Session(engine) as session:
        date_iso = (
            func.substr(Enterprise.StartDate, 7, 4)
            .concat("-")
            .concat(func.substr(Enterprise.StartDate, 4, 2))
            .concat("-")
            .concat(func.substr(Enterprise.StartDate, 1, 2))
        )
         
        # Recherche des contacts téléphoniques
        telephone = select(Contact.id).where(
            Contact.EntityNumber == Enterprise.EnterpriseNumber,
            Contact.ContactType == "TEL"
        ).exists()

        # Requête principale
        requete = (
            select(
                Enterprise.EnterpriseNumber,
                Enterprise.StartDate
            )
            .where(
                Enterprise.Status == "AC",
                func.date(date_iso) < func.date("now", "-100 years"),
                ~telephone
            )
        )

        resultats = session.execute(requete).all()

        # Exportation des résultats
        (RACINE / "resultats").mkdir(exist_ok=True)

        df = pd.DataFrame(
            resultats,
            columns=["Entreprise", "Date_creation"]
        )

        df.to_csv(
            RACINE / "resultats/Q2_centenaire_sans_telephone.csv",
            index=False,
            encoding="utf-8-sig"
        )

        print("Q2 - Nombre de résultats :", len(resultats))


def question_3():

    with Session(engine) as session:

        nombre = func.count(
            Establishment.EstablishmentNumber
        )

        requete = (
            select(
                Enterprise.EnterpriseNumber,
                nombre.label("Nombre_etablissements")
            )
            .join(
                Establishment,
                Enterprise.EnterpriseNumber
                == Establishment.EnterpriseNumber
            )
            .group_by(Enterprise.EnterpriseNumber)
            .order_by(nombre.desc())
            .limit(10)
        )

        resultats = session.execute(requete).all()

        df = pd.DataFrame(
            resultats,
            columns=["Entreprise", "Nombre_etablissements"]
        )

        (RACINE / "resultats").mkdir(exist_ok=True)

        df.to_csv(
            RACINE / "resultats/Q3_top10_etablissements.csv",
            index=False,
            encoding="utf-8-sig"
        )

        print(df)

def question_4():

    with Session(engine) as session:

        nombre = func.count(Enterprise.EnterpriseNumber)

        requete = (
            select(
                Enterprise.JuridicalForm,
                Code.Description,
                nombre.label("Nombre_entreprises")
            )
            .join(
                Code,
                Enterprise.JuridicalForm == Code.Code
            )
            .where(
                Enterprise.Status == "AC",
                Code.Category == "JuridicalForm",
                Code.Language == "FR"
            )
            .group_by(
                Enterprise.JuridicalForm,
                Code.Description
            )
            .order_by(nombre.desc())
        )

        resultats = session.execute(requete).all()

        df = pd.DataFrame(
            resultats,
            columns=[
                "Code_juridique",
                "Forme_juridique",
                "Nombre_entreprises"
            ]
        )

        (RACINE / "resultats").mkdir(exist_ok=True)

        df.to_csv(
            RACINE / "resultats/Q4_formes_juridiques.csv",
            index=False,
            encoding="utf-8-sig"
        )

        print(df)

def requete_restauration():

    return (
        select(
            Enterprise.EnterpriseNumber,
            Activity.NaceCode,
            Activity.NaceVersion,
            Activity.Classification
        )
        .join(
            Activity,
            Enterprise.EnterpriseNumber == Activity.EntityNumber
        )
        .where(
            Activity.NaceCode == "56111",
            Activity.NaceVersion == "2025",
            Activity.Classification == "MAIN"
        )
        .distinct()
    )


def question_5():

    with Session(engine) as session:

        resultats = session.execute(
            requete_restauration()
        ).all()

        df = pd.DataFrame(
            resultats,
            columns=[
                "Entreprise",
                "Code_NACE",
                "Version",
                "Classification"
            ]
        )

        (RACINE / "resultats").mkdir(exist_ok=True)

        df.to_csv(
            RACINE / "resultats/Q5_restauration.csv",
            index=False,
            encoding="utf-8-sig"
        )

        print("Q5 - Nombre de résultats :", len(df))

def question_6():

    sql = str(
        requete_restauration().compile(
            engine,
            compile_kwargs={"literal_binds": True}
        )
    )

    with engine.begin() as connexion:

        # Suppression de notre index s'il existe déjà
        connexion.execute(text(
            "DROP INDEX IF EXISTS idx_activity_nace"
        ))

        # Analyse avant indexation
        avant = connexion.execute(
            text("EXPLAIN QUERY PLAN " + sql)
        ).all()

        # Création de l'index
        connexion.execute(text(
            "CREATE INDEX idx_activity_nace "
            "ON activity (NaceCode)"
        ))

        # Analyse après indexation
        apres = connexion.execute(
            text("EXPLAIN QUERY PLAN " + sql)
        ).all()

    rapport = (
        "AVANT INDEXATION\n"
        + "\n".join(str(ligne) for ligne in avant)
        + "\n\nAPRES INDEXATION\n"
        + "\n".join(str(ligne) for ligne in apres)
    )

    print(rapport)

    (RACINE / "resultats").mkdir(exist_ok=True)

    Path(RACINE / "resultats/Q6_indexation.txt").write_text(
        rapport,
        encoding="utf-8"
    )

if __name__ == "__main__":
    question_1()
    question_2()
    question_3()
    question_4()
    question_5()
    question_6()
