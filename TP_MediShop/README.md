# MediShop — API REST de matériel médical

TP Master IA Data Dev : CRUD de produits avec Django REST Framework, SQLite et une interface HTML/CSS/JavaScript. Catalogue fictif pour les professionnels de santé.

## Installation (PowerShell, Windows)

Depuis le dossier contenant `manage.py`, avec Python compatible avec les dépendances (Python 3.15 utilisé pour le TP) :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata demo_products
python manage.py runserver
```

Sur Linux/Codespaces, activer avec `source .venv/bin/activate` à la place.

Ouvrir http://127.0.0.1:8000/ pour le catalogue. Pour l'administration, créer son propre compte avec `python manage.py createsuperuser` (serveur arrêté), puis ouvrir `/admin/`. La base personnelle n'est pas distribuée. Charger les données de démonstration uniquement sur une base de test neuve.

## Endpoints

| Méthode | Route | Action | Succès |
|---|---|---|---|
| GET | /api/products/ | Liste | 200 |
| GET | /api/products/1/ | Détail | 200 |
| POST | /api/products/new/ | Création | 201 |
| PUT | /api/products/1/update/ | Mise à jour complète | 200 |
| PATCH | /api/products/1/update/ | Mise à jour partielle | 200 |
| DELETE | /api/products/1/delete/ | Suppression | 204 |

## Architecture

```mermaid
flowchart TD
 A[Frontend HTML CSS JavaScript] -->|HTTP fetch| B[urls.py]
 B --> C[views.py : CRUD]
 C <-->|Validation et conversion| D[serializers.py]
 C <--> E[models.py : ORM]
 E <--> F[(SQLite)]
 C -->|Réponse JSON| A
```

`settings.py` déclare les applications ; `models.py` définit les données ; les migrations créent les tables ; `serializers.py` valide et convertit ; `views.py` traite ; `urls.py` route ; `script.js` appelle l'API.

Tests manuels réalisés pendant le TP : GET liste et détail (200), POST (201), PATCH (200), DELETE (204). Le test PUT et les tests complets du frontend restent à effectuer. Le projet est un exercice local : DEBUG actif et API sans contrôle d'accès spécifique, ne pas déployer publiquement en l'état. Les prix et stocks sont fictifs.
