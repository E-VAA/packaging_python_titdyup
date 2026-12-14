# Répartition des tâches et planning

## 1. Répartition

| Membre | Rôle | Fichiers |
|---|---|---|
| P1 | Cœur métier | `categories.py`, `scanner.py`, `organizer.py`, `test_categories.py`, `test_scanner.py`, `test_organizer.py` |
| P2 | Interface et qualité | `cli.py`, `log.py`, `__main__.py`, `__init__.py`, `pyproject.toml`, `test_cli.py`, `README.md` |
| P1 + P2 | Commun | Création du dépôt, documentation `docs/`, tests finaux, rapport, soutenance |

## 2. Planning détaillé (dans l'ordre)

Légende : **[En parallèle]** en même temps · **[Attend]** attend l'autre · **[Ensuite]** après l'action précédente

Tout le travail se fait sur `main`. Chacun modifie uniquement ses propres fichiers (voir §1). Avant chaque séance : `git pull`.

### Étape 1 : Fondations (version 0.1.0)
- **[En parallèle]** **P1** : complète `categories.py` (extensions `.epub`, `.xml`, `.iso`..., cas limites : sans extension, majuscules, `archive.tar.gz`) et ses tests dans `test_categories.py`.
- **[En parallèle]** **P2** : vérifie `pyproject.toml`, `__init__.py`, `__main__.py` et `log.py`, puis écrit un test du logging (`-v`, `--log-file`).

**Fin de l'étape** : `tidyup list-categories` fonctionne, `pytest` passe. Les deux font `git pull`, puis passage en **0.1.0**.

### Étape 2 : Cœur du programme (version 0.2.0)
1. **[En parallèle]** **P1** : complète `scanner.py` et `organizer.py` (conflits de noms, `--dry-run`, erreurs de permission) et écrit `test_scanner.py` et `test_organizer.py` (plusieurs fichiers, conflits `(1)` `(2)`, dossier vide, doctest sur `unique_destination`).
2. **[En parallèle]** **P2** : complète `cli.py` (options, messages d'erreur, codes de sortie) et les tests de `list-categories`, `--version`, dossier invalide dans `test_cli.py`.
3. **[Attend]** **P2** attend que P1 ait poussé `organizer.py` pour tester `tidyup organize --dry-run` dans `test_cli.py`.
4. **[Ensuite]** **P2** : écrit ce test, puis pousse.

**Fin de l'étape** : `tidyup organize --dry-run` fonctionne de bout en bout, `pytest` passe. Passage en **0.2.0**.

### Étape 3 : Intégration (version 0.3.0)
**[Attend]** Cette étape attend la fin de l'étape 2.

- **[En parallèle]** **P1** : teste `tidyup organize --dry-run` puis `tidyup organize` sur un dossier factice avec des fichiers variés.
- **[En parallèle]** **P2** : teste l'installation dans un venv **vierge** (`pip install .`), puis `tidyup` depuis n'importe quel dossier.
- **[Ensuite]** Chacun signale les problèmes trouvés dans la partie de l'autre, qui corrige.

**Fin de l'étape** : le package fonctionne de bout en bout. Passage en **0.3.0**.

### Étape 4 : Relecture croisée
- **[En parallèle]** **P1** relit les commits de P2, **P2** relit les commits de P1 (onglet « Commits » sur GitHub).
- **[Ensuite]** Corrections éventuelles par l'auteur, puis `pytest` sur le dépôt à jour.

**Fin de l'étape** : code relu par les deux, tests verts.

### Étape 5 : Bonus (optionnel, version 0.4.0)
- **[En parallèle]** **P1** : tri par date ou détection de doublons.
- **[En parallèle]** **P2** : confirmation avant déplacement.

Le bonus de P1 ajoute probablement une option dans `cli.py` (fichier de P2) :
1. **P1** prévient P2 avant de toucher à `cli.py`.
2. **[Ensuite]** P1 modifie `cli.py` et pousse.
   - **[Attend]** **P2** ne touche pas à `cli.py` tant que P1 n'a pas poussé.
3. **[Ensuite]** P2 fait `git pull`, puis ajoute sa propre option.

Si vous sautez le bonus, passez directement à l'étape 6.

### Étape 6 : Documentation
`README.md` est le fichier de P2, donc il faut s'organiser pour éviter un conflit.

1. **P2** : finalise le README (vrais noms, vrai lien GitHub, sections Utilisation et Tests) et met à jour `docs/versions.md`, puis pousse.
   - **[Attend]** **P1** attend que le README soit poussé.
2. **[Ensuite]** **P1** : fait `git pull`, ajoute la section « Fonctionnement » dans le README, puis pousse.
3. **[Ensuite]** **P2** relit le commit de P1.

**[En parallèle]** Pendant que P2 finalise le README, P1 peut préparer le texte de sa section dans un brouillon (hors dépôt).

### Étape 7 : Vérification finale (version 1.0.0)
1. **P1** : teste sur un dossier factice et signale tout problème.
2. **[Ensuite]** **P2** : pilote la checklist de rendu (§4) et coche chaque ligne.
   - **[Attend]** P2 attend le retour de P1 avant de cocher les tests.
3. **[Ensuite]** Passage en **1.0.0**.

### Étape 8 : Rapport et soutenance
- **[En parallèle]** **P1** prépare sa partie (cœur métier), **P2** prépare la sienne (CLI, packaging, qualité).
- **[Ensuite]** Répétition à deux : chacun doit pouvoir répondre sur la partie de l'autre.