# Architecture et logique — Python & Data

> Fiche de révision : apprendre à structurer sa pensée avant d'écrire du code.
> Trois questions : qu'est-ce que je reçois ? Qu'est-ce que je veux obtenir ? Comment passer de l'un à l'autre ?

## 1. Chronologie de conception

```mermaid
flowchart TD
 A["1. Comprendre tout l'énoncé"] --> B["2. Identifier les données d'entrée"]
 B --> C["3. Définir le résultat attendu"]
 C --> D["4. Décomposer en étapes : algorithme"]
 D --> E["5. Préparer Python, venv et dépendances"]
 E --> F["6. Écrire le code par petites étapes"]
 F --> G["7. Tester et corriger"]
 G --> H["8. Documenter, commit, push"]
 G -->|Si erreur| F
 classDef blue fill:#dbeafe,stroke:#2563eb,color:#172554
 classDef green fill:#dcfce7,stroke:#15803d,color:#14532d
 class A,B,C,D blue
 class E,F,G,H green
```

| Phase | Question à se poser | Exemple KBO |
|---|---|---|
| Besoin | Que demande le professeur ? | Trouver les entreprises de restauration |
| Entrées | Quelles données ai-je ? | Base SQLite, tables Enterprise et Activity |
| Sortie | Quel résultat dois-je fournir ? | Tableau CSV |
| Algorithme | Quelles étapes sont nécessaires ? | Sélectionner, joindre, filtrer, dédoublonner |
| Outils | De quelles bibliothèques ai-je besoin ? | SQLAlchemy et Pandas |
| Code | Comment découper le traitement ? | Une fonction pour construire la requête, une pour l'exécuter |
| Tests | Le résultat est-il conforme ? | Vérifier les lignes et les critères |
| Publication | Tout est-il visible sur GitHub ? | Commit, push, contrôle des fichiers distants |

## 2. Le raccourci mental universel : Input → Process → Output

```mermaid
flowchart LR
 A["INPUT<br/>CSV, API, SQLite, saisie"] --> B["PROCESS<br/>Nettoyer, filtrer, calculer, joindre"] --> C["OUTPUT<br/>CSV, rapport, graphique"]
 classDef blue fill:#dbeafe,stroke:#2563eb,color:#172554
 classDef teal fill:#ccfbf1,stroke:#0f766e,color:#134e4a
 classDef green fill:#dcfce7,stroke:#15803d,color:#14532d
 class A blue
 class B teal
 class C green
```

Avant de coder, écrire en français les étapes du traitement. C'est le pseudo-code.

Exemple : lire un CSV de mesures sonores fictives, sélectionner les lignes dépassant 85 dB(A), afficher et exporter le résultat. Ce seuil est ici un exemple de filtrage, pas une évaluation réglementaire complète de l'exposition.

## 3. Architecture d'un fichier Python

```mermaid
flowchart TD
 A["IMPORTS : outils"] --> B["CONFIGURATION : chemins, constantes, moteur"]
 B --> C["CLASSES / MODÈLES : si nécessaire"]
 C --> D["FONCTIONS : définir les tâches"]
 D --> E["PROGRAMME PRINCIPAL : main"]
 E --> F["APPELS : exécuter les tâches"]
 F --> G["RÉSULTATS : afficher ou exporter"]
 classDef blue fill:#dbeafe,stroke:#2563eb,color:#172554
 classDef orange fill:#ffedd5,stroke:#c2410c,color:#7c2d12
 classDef green fill:#dcfce7,stroke:#15803d,color:#14532d
 class A,B,C blue
 class D,E orange
 class F,G green
```

Cette organisation est une convention utile, pas une obligation. Les résultats peuvent être produits à l'intérieur des fonctions.

```python
# 1. Imports
import pandas as pd

# 2. Configuration
SEUIL = 85

# 3. Fonctions
def filtrer(mesures):
    return mesures[mesures["db"] > SEUIL]

def main():
    mesures = pd.DataFrame({"db": [80, 90, 87]})
    resultat = filtrer(mesures)
    print(resultat)
    resultat.to_csv("resultats.csv", index=False)

# 4. Point d'entrée
if __name__ == "__main__":
    main()
```

Le bloc main est exécuté quand le fichier est lancé directement, pas lorsqu'il est importé comme module. Les instructions situées hors des fonctions et hors de ce bloc sont exécutées aussi lors de l'import.

## 4. Chronologie d'exécution : définir ≠ appeler

```python
def calcul(a, b):
    return a + b

resultat = calcul(10, 5)
total = resultat * 2
print(total)
```

```mermaid
flowchart TD
 A["def calcul : définition"] --> B["calcul(10, 5) : appel"]
 B --> C["return 15"]
 C --> D["resultat = 15"]
 D --> E["total = 15 × 2 = 30"]
 E --> F["print(total) : affiche 30"]
```

Python exécute les instructions de niveau module dans l'ordre. Le corps d'une fonction est exécuté au moment de son appel.

| Mot-clé | Rôle |
|---|---|
| def | Définir une fonction |
| paramètres | Noms des valeurs reçues par la fonction |
| arguments | Valeurs fournies lors de l'appel |
| return | Terminer la fonction et renvoyer une valeur |
| print | Afficher une information |
| if / elif / else | Prendre une décision |
| for / while | Répéter une action |
| try / except | Gérer une exception |
| class | Définir une classe |
| import | Charger un module ou un outil |

## 5. print et return : la différence essentielle

```mermaid
flowchart TD
 A["Fonction : calcul 10 + 5"] --> B["print(15)"]
 A --> C["return 15"]
 B --> D["Terminal : 15"]
 B --> E["Sans return explicite : None"]
 C --> F["Variable resultat = 15"]
 F --> G["Réutilisation : resultat × 2"]
```

```python
def calcul(a, b):
    print(a + b)

resultat = calcul(10, 5)
print(resultat)
# Affiche 15 puis None
```

```python
def calcul(a, b):
    return a + b

resultat = calcul(10, 5)
print(resultat * 2)
# Affiche 30
```

**print montre ; return transmet.** Une fonction qui ne rencontre pas de return explicite renvoie None.

## 6. Enchaîner les fonctions et éviter les répétitions (DRY)

```python
def addition(a, b):
    return a + b

def multiplier(nombre):
    return nombre * 3

resultat = addition(4, 6)
final = multiplier(resultat)
print(final)  # 30
```

```mermaid
flowchart LR
 A["4 et 6"] --> B["addition()"] --> C["10"] --> D["multiplier()"] --> E["30"]
```

DRY = Don't Repeat Yourself. Une fonction a un rôle clair ; plusieurs traitements peuvent réutiliser son résultat.

## 7. Application à SQLAlchemy : TP KBO, questions 5 et 6

```mermaid
flowchart TD
 A["requete_restauration()"] --> B["Q5 : exécuter la requête"]
 A --> C["Q6 : compiler la requête en SQL"]
 B --> D["DataFrame Pandas"]
 D --> E["CSV : 36 entreprises dans l'échantillon"]
 C --> F["EXPLAIN QUERY PLAN avant"]
 F --> G["CREATE INDEX sur NaceCode"]
 G --> H["EXPLAIN QUERY PLAN après"]
 H --> I["Rapport TXT : SCAN → SEARCH"]
```

La fonction commune construit et renvoie la requête, sans l'exécuter. Q5 utilise une Session pour récupérer les résultats ; Q6 compare les plans d'exécution. Le rapport montre l'utilisation de l'index, pas un gain de temps mesuré.

| Élément | Rôle |
|---|---|
| Engine | Configure la connexion |
| Modèle ORM | Classe Python associée à une table |
| Session | Exécute les opérations ORM |
| select | Choisit les colonnes ou objets |
| join | Relie les tables |
| where | Filtre |
| distinct | Élimine les lignes identiques du résultat |
| execute | Exécute la requête |
| all | Récupère les résultats |
| DataFrame | Organise les données en tableau |
| to_csv | Exporte |
| EXPLAIN QUERY PLAN | Décrit la stratégie de recherche SQLite |
| CREATE INDEX | Crée une structure facilitant certaines recherches |

[Code KBO](../../TP_KBO/04_requetes/09_requetes.py) · [Rapport Q6](../../TP_KBO/resultats/Q6_indexation.txt)

## 8. Architecture d'un projet avec plusieurs fichiers

Exemple pédagogique, à adapter à la taille du projet :

```text
mon_projet/
├── main.py          # Orchestration des actions
├── database.py      # Connexion à la base
├── models.py        # Description des tables
├── requetes.py      # Fonctions de recherche
├── resultats/       # Fichiers produits
├── tests/           # Vérifications
├── requirements.txt # Dépendances
├── .gitignore       # Fichiers à ne pas versionner
└── README.md        # Explication du projet
```

```mermaid
flowchart TD
 A["main.py"] --> B["requetes.py"]
 B --> C["models.py"]
 B --> D["database.py"]
 D --> E["SQLite"]
 B --> F["resultats/"]
```

Pour un petit exercice, un seul fichier suffit. Séparer quand cela améliore la compréhension.

## 9. Checklist avant de rendre un TP

- [ ] J'ai lu toutes les questions de l'énoncé.
- [ ] J'ai identifié les entrées, traitements et sorties.
- [ ] Je peux expliquer chaque fonction et chaque résultat.
- [ ] J'ai testé le code sur les cas demandés.
- [ ] J'ai vérifié les dépendances et les fichiers à exclure.
- [ ] J'ai comparé les fichiers rendus à l'énoncé complet.
- [ ] J'ai fait git status, git add (fichiers voulus), git commit et git push.
- [ ] J'ai vérifié sur GitHub que le professeur peut accéder aux fichiers attendus.

Si des changements ont été publiés directement sur GitHub : vérifier git status puis git pull dans Codespaces pour les récupérer.

## 10. Mini-révision active

1. Par quoi commencer avant de coder ?
2. Quelle différence entre définir et appeler une fonction ?
3. Que renvoie une fonction sans return explicite ?
4. Pourquoi créer une fonction commune aux questions 5 et 6 ?
5. Pourquoi indexer NaceCode ?

<details>
<summary>Afficher les réponses</summary>

1. Comprendre le besoin, les entrées et le résultat attendu, puis décomposer le traitement.
2. def prépare la fonction ; son appel exécute son corps.
3. None.
4. Réutiliser la même requête et éviter les répétitions (DRY).
5. La requête filtre sur cette colonne ; l'index peut faciliter la recherche.

</details>

**Réflexe : objectif → données → résultat attendu → étapes → code → tests → publication.**
