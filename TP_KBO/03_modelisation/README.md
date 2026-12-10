# 03 - Modélisation

- `modelisation.py` : sept modèles SQLAlchemy et création des tables SQLite.
- `07_import_donnees.py` : import par lots de 5 000 lignes, avec contrôle préalable des tables non vides.
- `08_verification_import.py` : décompte des lignes.
- `06_modelisation.py` : ancienne version conservée pour l'historique, ne pas exécuter.

La table contact utilise une clé primaire technique `id` pour accepter plusieurs contacts de même type pour une entité. Le contrôle de non-vacuité ne garantit pas la complétude d'une table.
