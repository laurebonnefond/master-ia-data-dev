# Carnet de commandes --- Master IA Data Dev

> Ton aide-mémoire évolutif pour Python, SQL, SQLAlchemy, Git et VS
> Code.
>
> **Méthode :** pour chaque commande, retiens son objectif, l'endroit où
> l'exécuter et le résultat attendu. Tu n'as pas besoin de tout
> mémoriser par cœur : apprends à retrouver et à comprendre les
> commandes.

------------------------------------------------------------------------

## 0. Comprendre où taper une commande

### Schéma — Où suis-je ?
```mermaid
flowchart TD
 A["Où taper ma commande ?"] --> B["Terminal : PowerShell ou Bash"]
 A --> C["Interpréteur Python : >>>"]
 A --> D["Fichier .py ou cellule .ipynb"]
 B --> E["git, pip, python mon_fichier.py"]
 C --> F["print, import, calculs"]
 D --> G["Code Python à enregistrer et exécuter"]
 classDef bleu fill:#dbeafe,stroke:#2563eb,color:#172554
 classDef vert fill:#dcfce7,stroke:#15803d,color:#14532d
 class B,C,D bleu
 class E,F,G vert
```


  -----------------------------------------------------------------------
  Ce que tu vois          Où tu te trouves        Ce que tu peux y faire
  ----------------------- ----------------------- -----------------------
  `PS C:\\...>`           Terminal PowerShell     Commandes Windows, pip,
                                                  Git, lancement de
                                                  scripts

  `(.venv) PS C:\\...>`   PowerShell avec         Même chose, avec les
                          environnement virtuel   bibliothèques de ce
                          activé                  projet

  `>>>`                   Interpréteur Python     Instructions Python
                          interactif              comme `print()` ou
                                                  `import`

  Une cellule dans un     Notebook Jupyter        Code Python exécuté
  fichier `.ipynb`                                cellule par cellule
  -----------------------------------------------------------------------

**Repère important :** `python -m venv .venv` se tape dans le terminal,
pas dans un fichier Python.

Pour quitter l'interpréteur Python (`>>>`) : `exit()`.

------------------------------------------------------------------------

## 1. Démarrer un projet Python

### Schéma — Préparer son environnement
```mermaid
flowchart TD
 A["Ouvrir le dossier du projet"] --> B["python -m venv .venv"]
 B --> C["Activer .venv"]
 C --> D["Installer les bibliothèques avec pip"]
 D --> E["Écrire et exécuter le code"]
 E --> F["Enregistrer les dépendances"]
 F --> G["requirements.txt"]
```
**Codespaces (Bash/Linux) :** pour activer un environnement déjà créé, utiliser `source .venv/bin/activate`. La commande PowerShell ci-dessous concerne Windows.


### Créer un environnement virtuel

À faire une fois par projet, depuis le dossier du projet :

``` powershell
python -m venv .venv
```

### Activer l'environnement sous Windows / PowerShell

À refaire lorsque tu ouvres un nouveau terminal pour ce projet :

``` powershell
.\.venv\Scripts\Activate.ps1
```

Quand il est actif, tu dois voir `(.venv)` au début de la ligne du
terminal.

### Désactiver l'environnement

``` powershell
deactivate
```

### Vérifier Python et l'interpréteur utilisé

``` powershell
python --version
where.exe python
```

------------------------------------------------------------------------

## 2. Installer et gérer les bibliothèques avec pip

### Schéma — Python, pip, venv et requirements
```mermaid
flowchart LR
 A["Python : interpréteur"] --> B["venv : environnement isolé"]
 B --> C["pip : installe les paquets"]
 C --> D["SQLAlchemy, Pandas..."]
 D -->|"pip freeze"| E["requirements.txt"]
 E -->|"pip install -r"| F["Autre environnement"]
 classDef bleu fill:#dbeafe,stroke:#2563eb,color:#172554
 classDef vert fill:#dcfce7,stroke:#15803d,color:#14532d
 class A,B,C bleu
 class D,E,F vert
```


**Installer SQLAlchemy :**

``` powershell
python -m pip install sqlalchemy
```

**Vérifier l'installation :**

``` powershell
python -m pip show sqlalchemy
```

**Afficher les bibliothèques installées :**

``` powershell
python -m pip list
```

**Mettre pip à jour :**

``` powershell
python -m pip install --upgrade pip
```

**Enregistrer les dépendances du projet :**

``` powershell
python -m pip freeze > requirements.txt
```

**Réinstaller les dépendances d'un projet :**

``` powershell
python -m pip install -r requirements.txt
```

> Conseil : active d'abord le bon environnement `.venv`, puis installe
> les bibliothèques. Le fichier `requirements.txt` permet de recréer les
> dépendances du projet sur un autre ordinateur.

------------------------------------------------------------------------

## 3. Exécuter du code Python

### Schéma — Définir, appeler, récupérer, afficher
```mermaid
flowchart TD
 A["def calcul : définir"] --> B["calcul : appeler avec des arguments"]
 B --> C["return : transmettre le résultat"]
 C --> D["Variable resultat"]
 D --> E["print : afficher ou réutiliser"]
```
```python
def calcul(a, b):
    return a + b

resultat = calcul(10, 5)
print(resultat)  # 15
```

| print() | return |
|---|---|
| Affiche dans le terminal | Renvoie une valeur à l'appelant |
| Ne transmet pas la valeur affichée | Permet de stocker et réutiliser la valeur |
| Sans return explicite, la fonction renvoie None | Termine l'exécution de la fonction |

### Schéma — Architecture classique d'un script
```mermaid
flowchart TD
 A["Imports"] --> B["Configuration et constantes"]
 B --> C["Classes / modèles si nécessaires"]
 C --> D["Définition des fonctions"]
 D --> E["if __name__ == '__main__':"]
 E --> F["Appels de fonctions et résultats"]
```
Cette organisation est une convention, non une obligation. Le corps d'une fonction s'exécute lorsqu'elle est appelée.

[Approfondir : architecture et logique](01_Architecture_et_logique/README.md)


**Lancer l'interpréteur interactif :**

``` powershell
python
```

**Quitter l'interpréteur :**

``` python
exit()
```

**Exécuter un fichier Python depuis le terminal :**

``` powershell
python mon_fichier.py
```

**Exécuter une instruction directement depuis PowerShell :**

``` powershell
python -c "print('Bonjour')"
```

**Tester SQLAlchemy et afficher sa version :**

``` powershell
python -c "import sqlalchemy; print(sqlalchemy.__version__)"
```

------------------------------------------------------------------------

## 4. SQLAlchemy --- les premières notions ORM

### Carte synthétique — Qui fait quoi dans un ORM ?
```mermaid
flowchart TD
 A["Programme Python"] --> B["Modèles : classes et colonnes"]
 A --> C["Engine : connexion"]
 A --> D["Session : opérations ORM"]
 B --> E["select / join / where"]
 E --> D
 D --> C
 C --> F["Base SQLite"]
 D --> G["execute / scalars / all : lecture"]
 D --> H["add / delete : changements"]
 H --> I["commit : valider"]
 H --> J["rollback : annuler la transaction"]
 classDef bleu fill:#dbeafe,stroke:#2563eb,color:#172554
 classDef vert fill:#dcfce7,stroke:#15803d,color:#14532d
 class B,C,D bleu
 class G,I,J vert
```

### Schéma — Requête Data du TP KBO
```mermaid
flowchart LR
 A["select : colonnes"] --> B["join : relier"]
 B --> C["where : filtrer"]
 C --> D["distinct : dédoublonner"]
 D --> E["execute + all"]
 E --> F["DataFrame"]
 F --> G["to_csv"]
```

**Index :** `CREATE INDEX` crée une structure facilitant certaines recherches. `EXPLAIN QUERY PLAN` permet de vérifier si SQLite utilise cet index. Un plan amélioré ne prouve pas à lui seul un gain de temps mesuré.


### Les quatre éléments à distinguer

  Élément      Rôle
  ------------ -----------------------------------------------------
  `Engine`     Configure la connexion à la base de données
  `Model`      Une classe Python décrit une table
  `Session`    Sert à lire et préparer les changements
  `commit()`   Valide la transaction et enregistre les changements

### Créer un moteur SQLite

``` python
from sqlalchemy import create_engine

engine = create_engine("sqlite:///hangouts.db", echo=True)
```

`echo=True` affiche les requêtes SQL générées, ce qui est utile pendant
l'apprentissage.

### Déclarer une base et un modèle

``` python
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class Utilisateur(Base):
    __tablename__ = "utilisateur"

    id: Mapped[int] = mapped_column(primary_key=True)
    prenom: Mapped[str]
```

### Créer les tables

``` python
Base.metadata.create_all(engine)
```

### Ouvrir une session

``` python
from sqlalchemy.orm import Session

with Session(engine) as session:
    # opérations sur la base ici
    pass
```

### Mémo des opérations courantes

  Objectif                              SQLAlchemy
  ------------------------------------- -----------------------------------------
  Ajouter un objet à la session         `session.add(objet)`
  Valider les changements               `session.commit()`
  Annuler les changements non validés   `session.rollback()`
  Chercher par clé primaire             `session.get(Utilisateur, 1)`
  Supprimer un objet                    `session.delete(objet)`
  Construire une requête SELECT         `select(Utilisateur)`
  Filtrer une requête                   `.where(Utilisateur.prenom == "Alice")`
  Récupérer une liste d'objets          `session.scalars(requete).all()`

**Attention :** `session.add(objet)` prépare l'ajout ; c'est
`session.commit()` qui valide son enregistrement. `rollback()` annule
les changements de la transaction qui n'ont pas été validés.

------------------------------------------------------------------------

## 5. Git --- les commandes essentielles

### Schéma — Le trajet de mes fichiers
```mermaid
flowchart TD
 A["Fichiers de travail"] -->|"git add"| B["Zone de préparation"]
 B -->|"git commit"| C["Historique Git local"]
 C -->|"git push"| D["GitHub : dépôt distant"]
 D -->|"git pull"| A
 classDef bleu fill:#dbeafe,stroke:#2563eb,color:#172554
 classDef vert fill:#dcfce7,stroke:#15803d,color:#14532d
 class A,B,C bleu
 class D vert
```
`git status` permet de contrôler les modifications à chaque étape. Avant un pull, vérifier si des modifications locales sont en attente. Avant un commit, vérifier les fichiers préparés : préférer `git add chemin/du/fichier` si l'on ne souhaite pas tout publier.

**Attention :** le commit Git enregistre une version du code ; le commit SQLAlchemy valide une transaction dans la base. Ce sont deux opérations différentes.


À exécuter dans le terminal, depuis le dossier du dépôt Git.

  Objectif                             Commande
  ------------------------------------ ---------------------------
  Initialiser un dépôt                 `git init`
  Voir l'état des fichiers             `git status`
  Ajouter tous les changements         `git add .`
  Créer un commit                      `git commit -m "message"`
  Envoyer les commits                  `git push`
  Récupérer les changements distants   `git pull`
  Consulter l'historique               `git log --oneline`

> `git push` suppose que le dépôt distant est déjà configuré et que la
> branche est correctement reliée.

------------------------------------------------------------------------

## 6. VS Code --- repères pratiques

### Schéma — Local, distant et cloud
```mermaid
flowchart TD
 A["GitHub : dépôt distant"] <-->|"pull / push"| B["VS Code local + Git installé"]
 A <-->|"pull / push"| C["Codespaces : VS Code et Git dans le cloud"]
 A <-->|"lecture / modifications autorisées"| D["ChatGPT connecté à GitHub"]
```
Sur un PC professionnel sans Git installé, Codespaces permet de travailler depuis le navigateur. Les bases locales et fichiers ignorés ne sont pas automatiquement transférés.


-   **Open Folder** : ouvrir le dossier du projet. C'est le meilleur
    point de départ.
-   **Terminal \> New Terminal** : ouvrir un terminal.
-   **Fichier `.py`** : fichier de code Python ; le bouton « Run Python
    File » peut apparaître si l'extension Python est installée et le
    fichier reconnu.
-   **Fichier `.ipynb`** : notebook Jupyter ; exécuter une cellule avec
    le triangle de lecture de la cellule. Un noyau Python doit être
    sélectionné.
-   **Fichier `.md`** : document Markdown pour tes notes et fiches.

Le bouton Play n'est pas universel : il dépend du type de fichier et des
extensions installées. Pour exécuter un script, tu peux toujours
utiliser le terminal avec `python mon_fichier.py`.

------------------------------------------------------------------------

## 7. Dépannage --- erreurs fréquentes

### Arbre de décision — Mon programme ne fonctionne pas
```mermaid
flowchart TD
 A["Lire le message d'erreur"] --> B{"Quel type de problème ?"}
 B -->|"Commande inconnue"| C["Vérifier terminal, installation et PATH"]
 B -->|"ModuleNotFoundError"| D["Vérifier .venv et pip show"]
 B -->|"SyntaxError"| E["Vérifier syntaxe et indentation"]
 B -->|"Fichier introuvable"| F["Vérifier dossier courant et chemins"]
 B -->|"Résultat incorrect"| G["Vérifier données, filtres et étapes"]
 C --> H["Relancer et contrôler"]
 D --> H
 E --> H
 F --> H
 G --> H
```


  -----------------------------------------------------------------------
  Message ou situation                Première vérification
  ----------------------------------- -----------------------------------
  `ModuleNotFoundError`               Vérifier que le bon `.venv` est
                                      activé et que le paquet y est
                                      installé

  `(.venv)` absent                    Activer l'environnement avec
                                      `.\.venv\Scripts\Activate.ps1`

  `>>>` apparaît                      Tu es dans Python interactif ;
                                      `exit()` permet d'en sortir

  `No Folder Opened`                  Ouvrir le dossier du projet avec
                                      **Open Folder**

  Pas de bouton Play                  Vérifier le type de fichier (`.py`
                                      ou `.ipynb`) et l'extension adaptée

  `SyntaxError`                       Vérifier la syntaxe et
                                      l'indentation du code
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 8. Comment enrichir ce carnet

Pour chaque nouvelle commande, ajoute une petite fiche selon ce modèle :

### Nom de la commande

-   **Commande :** `...`
-   **Où la taper :** terminal / Python / cellule notebook
-   **À quoi elle sert :** ...
-   **Quand l'utiliser :** ...
-   **Exemple :** ...
-   **Erreur fréquente :** ...

Ne cherche pas à recopier toutes les documentations. Note surtout les
commandes que tu utilises, celles que tu confonds et les erreurs que tu
as rencontrées.

------------------------------------------------------------------------

## 9. Structure conseillée du dossier de travail

``` text
MASTER_IA_DATA_DEV/
│
├── 00_CARNET/
│   ├── carnet_commandes.md
│   └── glossaire.md
│
├── 01_PYTHON/
│   ├── cours/
│   └── exercices/
│
├── 02_SQL/
│   ├── cours/
│   └── exercices/
│
├── 03_SQLALCHEMY_ORM/
│   ├── cours/
│   └── py_hangouts/
│
├── 04_GIT_GITHUB/
│   └── notes.md
│
└── 05_PROJETS/
    └── ...
```

### Où mettre `.venv` ?

Place `.venv` à la racine du projet Python concerné, par exemple dans
`03_SQLALCHEMY_ORM/py_hangouts/`, pas dans le dossier général de tous
tes cours.

Ne versionne pas `.venv` sur GitHub : ajoute `.venv/` dans le fichier
`.gitignore`. Versionne plutôt le fichier `requirements.txt`.

------------------------------------------------------------------------

*Carnet de travail évolutif --- complète-le au fil des cours et des
exercices.*


## 10. Carte mentale — Le réflexe avant de coder

```mermaid
flowchart TD
 A["Objectif : lire tout l'énoncé"] --> B["Entrées : CSV, SQLite, API..."]
 B --> C["Sortie attendue"]
 C --> D["Algorithme : étapes en français"]
 D --> E["Choisir les outils et coder"]
 E --> F["Tester et corriger"]
 F --> G["Documenter et publier"]
 F -->|"Erreur"| E
```

```mermaid
flowchart LR
 A["INPUT : données"] --> B["PROCESS : traitement"] --> C["OUTPUT : résultat"]
```

**Mémo :** comprendre avant de coder ; définir avant d'appeler ; tester avant de publier.

[Le cours complet Architecture et logique](01_Architecture_et_logique/README.md)
