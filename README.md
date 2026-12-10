# tidyup

Organisateur automatique de fichiers : `tidyup` range le contenu de votre dossier
`~/Downloads` dans des sous-dossiers par catégorie (Images, Documents, Vidéos…).

## Fonctionnalités

- Classement par extension (Images, Documents, Videos, Audio, Archives, Code, Installateurs, Autres)
- Mode simulation `--dry-run` : rien n'est déplacé
- Gestion des conflits de noms (`photo.jpg` -> `photo (1).jpg`)
- Les téléchargements en cours (`.crdownload`, `.part`, `.tmp`) et les fichiers cachés sont ignorés
- Logging configurable (`-v`, `--log-file`)

## Installation

Python 3.10 ou plus est requis.

```bash
git clone https://github.com/<votre-compte>/packaging_python_tidyup.git
cd packaging_python_tidyup
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install .
```

Pour le développement (tests) : `pip install -e ".[dev]"`

## Utilisation

```bash
tidyup --help
tidyup organize --dry-run -v          # simulation détaillée de ~/Downloads
tidyup organize                       # trie ~/Downloads
tidyup organize --path ~/Desktop      # trie un autre dossier
tidyup list-categories                # affiche les catégories
tidyup --version
```

Le package peut aussi être lancé avec `python -m tidyup`.

> Conseil : essayez d'abord avec `--dry-run`, ou sur un dossier de test.

## Utilisation en tant que bibliothèque

```python
>>> from pathlib import Path
>>> from tidyup import categorize
>>> categorize(Path("cours.pdf"))
'Documents'

```

## Tests

```bash
pytest                  # tests unitaires + doctests (code et README)
```

## Structure du projet

```
src/tidyup/
├── cli.py          interface en ligne de commande
├── categories.py   extension -> catégorie
├── scanner.py      sélection des fichiers à traiter
├── organizer.py    déplacement des fichiers
└── log.py          configuration du logging
tests/              tests unitaires
```

## Auteurs

- P1 : cœur métier
- P2 : CLI, packaging, qualité