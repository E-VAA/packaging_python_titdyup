# tidyup

Projet de Master - Création d'un package
Organisateur automatique de fichiers : `tidyup` range le contenu de votre dossier
`~/Downloads` dans des sous-dossiers par catégorie (Images, Documents, Vidéos…).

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
src/tidyup/
├── cli.py          interface en ligne de commande
├── categories.py   extension -> catégorie
├── scanner.py      sélection des fichiers à traiter
├── organizer.py    déplacement des fichiers
└── log.py          configuration du logging
tests/              tests unitaires
```


## Les versions du package et évolutions 
V.1.0 -> Fonctionnalité catégories `categories.py`
```
# Doit afficher : tidyup 0.1.0

tidyup list-categories
# Doit afficher le tableau des catégories

python -m tidyup --help
# Doit afficher l'aide
```