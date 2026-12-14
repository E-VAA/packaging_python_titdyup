# tidyup

Projet de Master - Création d'un package
Organisateur automatique de fichiers : `tidyup` range le contenu de votre dossier `~/Downloads` dans des sous-dossiers par catégorie (Images, Documents, Vidéos…).
Participant : ...(P1), ...(P2)

## Les fonctionnalités du package

- Classement par extension (Images, Documents, Videos, Audio, Archives, Code, Installateurs, Autres)
- Mode simulation `--dry-run` : rien n'est déplacé
- Gestion des conflits de noms (`photo.jpg` -> `photo (1).jpg`)
- Les téléchargements en cours (`.crdownload`, `.part`, `.tmp`) et les fichiers cachés sont ignorés
- Logging configurable (`-v`, `--log-file`)

## Comment l'installer

Python 3.10 ou plus requis.
Commande :
```bash
git clone https://github.com/E-VAA/packaging_python_titdyup.git
cd packaging_python_tidyup
python -m venv .venv
source .venv/bin/activate        #pour Windows : .venv\Scripts\activate
pip install .
```

## La structure du projet

```
packaging_python_tidyup/
├── docs/
│   ├── repartition.md
│   ├── suivi_projet.md
│   └── versions.md
├── src/
│   └── tidyup/
│       ├── __init__.py
│       ├── cli.py          # Interface en ligne de commande
│       ├── categories.py   # Association extension → catégorie
│       ├── scanner.py     # Sélection des fichiers à traiter
│       ├── organizer.py   # Déplacement des fichiers
│       └── log.py         # Configuration du logging
└── tests/
    ├── test_categories.py
    ├── test_cli.py
    └── test_organizer.py

```
