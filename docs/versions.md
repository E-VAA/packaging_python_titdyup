# Versions du package

Le numéro de version est défini à deux endroits, qui doivent rester identiques :
`pyproject.toml` et `src/tidyup/__init__.py`.

## V0.1.0 : catégories (`categories.py`)

Ajouté :
- Association extension -> catégorie (`categorize`)
- Détection des téléchargements en cours (`is_temporary`)

Vérification :
```bash
tidyup --version
# Doit afficher : tidyup 0.1.0

tidyup list-categories
# Doit afficher les catégories et leurs extensions

python -m tidyup --help
# Doit afficher l'aide
```

## V0.2.0 : 



## V0.3.0 : 


## V0.4.0 : 

