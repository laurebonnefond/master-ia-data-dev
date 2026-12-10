# TP SQLAlchemy – KBO

Projet d'exploitation des données de la Banque-Carrefour des Entreprises belge, sur un échantillon de 20 000 entreprises.

## Architecture

- `01_audit/` : inspection des CSV, unicité des identifiants et vérification des relations.
- `02_echantillonnage/` : sélection des entreprises et données associées.
- `03_modelisation/` : modèles ORM, création de la base, importation et contrôle.
- `04_requetes/` : six fonctions répondant aux questions du TP.
- `05_optimisation/` : documentation de l'indexation (fonction Q6 dans le script 09).
- `resultats/` : cinq exports CSV et un rapport de plan d'exécution.

## Reproduire le TP

Depuis le dossier TP_KBO, avec Python et un environnement virtuel actif :

```bash
python -m pip install pandas "sqlalchemy>=2,<3"
```

Placer les CSV KBO d'origine dans TP_KBO : enterprise.csv, establishment.csv, denomination.csv, address.csv, activity.csv, contact.csv, code.csv et branch.csv (ce dernier pour l'audit).
Pour reproduire les résultats publiés, utiliser le même instantané KBO du 08/12/2026. Les données sources et la base SQLite ne sont pas publiées dans ce dépôt.

```bash
python 01_audit/01_audit_donnees.py
python 01_audit/02_analyse_relations.py
python 01_audit/03_verification_relations.py
python 02_echantillonnage/04_echantillonnage.py
python 02_echantillonnage/05_inspection_colonnes.py
python 03_modelisation/modelisation.py
python 03_modelisation/07_import_donnees.py
python 03_modelisation/08_verification_import.py
python 04_requetes/09_requetes.py
```

La base kbo.db et le dossier data_echantillon sont créés dans TP_KBO. L'importation par lots de 5 000 lignes évite de charger la totalité du CSV en mémoire. Pour reconstruire intégralement la base, travailler sur une nouvelle copie du projet plutôt que supprimer une base existante. Une table non vide est ignorée par le script d'import : cela évite une double importation mais ne garantit pas la complétude.

## Résultats de l'exécution initiale

| Table | Lignes |
|---|---:|
| enterprise | 20 000 |
| establishment | 36 741 |
| denomination | 23 657 |
| address | 20 000 |
| activity | 45 778 |
| contact | 6 001 |
| code | 21 468 |
| Total | 173 645 |

| Question | Résultat publié |
|---|---|
| Q1 – Sièges sociaux à Bruxelles, dénomination française | 481 lignes |
| Q2 – Entreprises actives de plus de 100 ans sans téléphone enregistré | 873 lignes |
| Q3 – Top 10 des entreprises par nombre d'établissements | 10 lignes ; maximum 1 052 |
| Q4 – Entreprises actives par forme juridique | 60 catégories |
| Q5 – Restauration à service complet, NACE 2025, code 56111, MAIN | 36 lignes |
| Q6 – Index sur activity.NaceCode | SCAN activity avant ; SEARCH activity USING INDEX idx_activity_nace après |

Les résultats sont consultables dans [resultats](resultats/). Q2 dépend de la date d'exécution. Q6 compare les plans d'exécution, sans mesure chronométrique.

## Limites méthodologiques

L'échantillon est constitué des 20 000 premières entreprises, et non d'un tirage aléatoire ; il n'est pas garanti représentatif. Les informations de dénomination, adresse, activité et contact sont filtrées au niveau des entreprises, pas des établissements. L'absence de téléphone enregistré ne signifie pas l'absence réelle de téléphone. Q4 exclut les formes juridiques sans correspondance française dans le dictionnaire. Les clés composites sont celles utilisées pour cet échantillon, sans garantie d'unicité sur l'intégralité des données KBO.

Les résultats publiés proviennent de l'exécution locale initiale ; la reconstruction intégrale après réorganisation des chemins sur GitHub reste à tester avec les CSV sources.
