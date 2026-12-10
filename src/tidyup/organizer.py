"""Logique de déplacement des fichiers."""

import logging
import shutil
from dataclasses import dataclass
from pathlib import Path

from tidyup.categories import categorize
from tidyup.scanner import scan

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class Move:
    """Un déplacement de fichier."""

    source: Path
    destination: Path


def unique_destination(destination: Path) -> Path:
    """Retourne un chemin libre, en ajoutant ``(1)``, ``(2)``... si besoin."""
    if not destination.exists():
        return destination
    counter = 1
    while True:
        candidate = destination.with_name(
            f"{destination.stem} ({counter}){destination.suffix}"
        )
        if not candidate.exists():
            return candidate
        counter += 1


def organize(directory: Path, dry_run: bool = False) -> list[Move]:
    """Range les fichiers de ``directory`` dans des sous-dossiers par catégorie.

    :param directory: dossier à organiser.
    :param dry_run: si vrai, simule sans rien déplacer.
    :return: la liste des déplacements effectués (ou simulés).
    :raises NotADirectoryError: si ``directory`` n'est pas un dossier.
    """
    directory = Path(directory)
    if not directory.is_dir():
        raise NotADirectoryError(f"Dossier introuvable : {directory}")

    moves: list[Move] = []
    for file in scan(directory):
        target_dir = directory / categorize(file)
        move = Move(file, unique_destination(target_dir / file.name))
        if dry_run:
            logger.info("[simulation] %s -> %s", move.source, move.destination)
            moves.append(move)
            continue
        try:
            target_dir.mkdir(exist_ok=True)
            shutil.move(str(move.source), str(move.destination))
        except OSError as exc:
            logger.error("Impossible de déplacer %s : %s", file.name, exc)
            continue
        logger.info("Déplacé %s -> %s", move.source, move.destination)
        moves.append(move)

    state = "simulé(s)" if dry_run else "déplacé(s)"
    logger.info("%d fichier(s) %s", len(moves), state)
    return moves