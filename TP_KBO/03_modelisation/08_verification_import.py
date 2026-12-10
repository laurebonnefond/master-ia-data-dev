from sqlalchemy import text
from modelisation import engine, RACINE

if not (RACINE / "kbo.db").is_file():
    raise FileNotFoundError("Base kbo.db absente.")

tables = [
    "enterprise",
    "establishment",
    "denomination",
    "address",
    "activity",
    "contact",
    "code"
]

with engine.connect() as connexion:

    for table in tables:

        resultat = connexion.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        )

        print(f"{table} : {resultat.scalar()} lignes")