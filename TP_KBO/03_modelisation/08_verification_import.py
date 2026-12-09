from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///kbo.db")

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