"""Recherche des fichiers à traiter dans un dossier."""

import logging
from collections.abc import Iterator
from pathlib import Path

from tidyup.categories import is_temporary

logger = logging.getLogger(__name__)


def scan(directory: Path) -> Iterator[Path]:
    """Liste les fichiers à ranger (niveau supérieur uniquement).

    Sont ignorés : les sous-dossiers, les fichiers cachés (commençant par un
    point) et les téléchargements en cours.
    """
    for path in sorted(Path(directory).iterdir()):
        if not path.is_file():
            continue
        if path.name.startswith("."):
            logger.debug("Ignoré (caché) : %s", path.name)
            continue
        if is_temporary(path):
            logger.debug("Ignoré (téléchargement en cours) : %s", path.name)
            continue
        yield path