# 01 – Audit et qualité des données

## Objectif

Analyser les fichiers CSV issus de la Banque-Carrefour des Entreprises (KBO) afin de vérifier leur structure, leur qualité et la cohérence de leurs relations.

## Scripts Python

| Script | Fonction |
|---|---|
| 01_audit_donnees.py | Inventaire des fichiers, colonnes et premières données |
| 02_analyse_relations.py | Analyse des identifiants, clés candidates et doublons |
| 03_verification_relations.py | Vérification des relations entre les fichiers |

## Méthodes et bibliothèques

- Python : automatisation des contrôles.
- Pandas : lecture et analyse des fichiers CSV.
- pathlib : gestion des chemins de fichiers.
- set() : constitution d'ensembles d'identifiants uniques.
- dropna() : exclusion des valeurs manquantes.
- enumerate() : suivi des lots de données.

## Résultats de l'audit

| Fichier | Lignes | Identifiants uniques | Doublons |
|---|---:|---:|---:|
| enterprise.csv | 1 975 304 | 1 975 304 | 0 |
| establishment.csv | 1 713 138 | 1 713 138 | 0 |
| branch.csv | 7 327 | 7 327 | 0 |

## Vérification des relations

| Fichier | Correspondances | Références orphelines |
|---|---:|---:|
| establishment.csv | 1 713 138 | 0 |
| branch.csv | 7 327 | 0 |

## Conclusion

Les contrôles réalisés montrent que les identifiants analysés sont uniques et que les références testées vers les entreprises correspondent toutes à un identifiant existant.

L'audit constitue la première étape avant l'échantillonnage et la modélisation relationnelle de la base de données.
