
# 1. Importer les outils SQLAlchemy
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# 2. Adresse de notre base de données
DATABASE_URL = "sqlite:///TP_Chinook/chinook.db"

# 3. Créer le moteur de connexion
engine = create_engine(DATABASE_URL, echo=True)

# 4. Définir la classe de base des modèles ORM
class Base(DeclarativeBase):
    pass

# 5. Préparer la création des sessions
SessionLocal = sessionmaker(bind=engine)
