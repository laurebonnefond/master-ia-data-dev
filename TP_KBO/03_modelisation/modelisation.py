
from sqlalchemy import create_engine, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import ForeignKey
from sqlalchemy import Text

# 1. Création de la base des modèles
class Base(DeclarativeBase):
    pass


# 2. Modèle de la table Enterprise
class Enterprise(Base):

    __tablename__ = "enterprise"

    EnterpriseNumber: Mapped[str] = mapped_column(
        String(20),
        primary_key=True
    )

    Status: Mapped[str] = mapped_column(String(2))

    JuridicalSituation: Mapped[str] = mapped_column(String(10))

    TypeOfEnterprise: Mapped[str] = mapped_column(String(10))

    JuridicalForm: Mapped[str] = mapped_column(String(10))

    JuridicalFormCAC: Mapped[str] = mapped_column(String(10))

    StartDate: Mapped[str] = mapped_column(String(10))

# Modèle de la table Establishment

class Establishment(Base):

    __tablename__ = "establishment"

    EstablishmentNumber: Mapped[str] = mapped_column(
        String(20),
        primary_key=True
    )

    StartDate: Mapped[str] = mapped_column(String(10))

    EnterpriseNumber: Mapped[str] = mapped_column(
        String(20),
        ForeignKey("enterprise.EnterpriseNumber")
    )


# Modèle de la table Denomination

class Denomination(Base):

    __tablename__ = "denomination"

    EntityNumber: Mapped[str] = mapped_column(
        String(20),
        primary_key=True
    )

    Language: Mapped[str] = mapped_column(
        String(2),
        primary_key=True
    )

    TypeOfDenomination: Mapped[str] = mapped_column(
        String(3),
        primary_key=True
    )

    Denomination: Mapped[str] = mapped_column(Text)


# Modèle de la table Address

class Address(Base):

    __tablename__ = "address"

    EntityNumber: Mapped[str] = mapped_column(
        String(20),
        primary_key=True
    )

    TypeOfAddress: Mapped[str] = mapped_column(
        String(3),
        primary_key=True
    )

    CountryNL: Mapped[str | None] = mapped_column(String(100))
    CountryFR: Mapped[str | None] = mapped_column(String(100))

    Zipcode: Mapped[str | None] = mapped_column(String(20))

    MunicipalityNL: Mapped[str | None] = mapped_column(Text)
    MunicipalityFR: Mapped[str | None] = mapped_column(Text)

    StreetNL: Mapped[str | None] = mapped_column(Text)
    StreetFR: Mapped[str | None] = mapped_column(Text)

    HouseNumber: Mapped[str | None] = mapped_column(String(20))
    Box: Mapped[str | None] = mapped_column(String(20))

    ExtraAddressInfo: Mapped[str | None] = mapped_column(Text)
    DateStrikingOff: Mapped[str | None] = mapped_column(String(10))


# Modèle de la table Activity

class Activity(Base):

    __tablename__ = "activity"

    EntityNumber: Mapped[str] = mapped_column(
        String(20),
        primary_key=True
    )

    ActivityGroup: Mapped[str] = mapped_column(
        String(10),
        primary_key=True
    )

    NaceVersion: Mapped[str] = mapped_column(
        String(10),
        primary_key=True
    )

    NaceCode: Mapped[str] = mapped_column(
        String(20),
        primary_key=True
    )

    Classification: Mapped[str] = mapped_column(
        String(10),
        primary_key=True
    )


# Modèle de la table Contact

class Contact(Base):
    __tablename__ = "contact"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    EntityNumber: Mapped[str] = mapped_column(String(20))

    EntityContact: Mapped[str] = mapped_column(String(20))

    ContactType: Mapped[str] = mapped_column(String(10))

    Value: Mapped[str] = mapped_column(Text)

class Code(Base):
    __tablename__ = "code"

    Category: Mapped[str] = mapped_column(
        String(50),
        primary_key=True
    )

    Code: Mapped[str] = mapped_column(
        String(50),
        primary_key=True
    )

    Language: Mapped[str] = mapped_column(
        String(2),
        primary_key=True
    )

    Description: Mapped[str] = mapped_column(Text)

# 3. Connexion à SQLite
from pathlib import Path
from sqlalchemy.engine import URL

RACINE = Path(__file__).resolve().parents[1]
engine = create_engine(URL.create("sqlite", database=str(RACINE / "kbo.db")))

# 4. Fonction de création des tables
def creer_tables():
    Base.metadata.create_all(engine)
    print("Tables créées :", list(Base.metadata.tables.keys()))

# 5. Exécution du programme
if __name__ == "__main__":
    creer_tables()
    