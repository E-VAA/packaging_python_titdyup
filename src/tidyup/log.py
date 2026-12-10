"""Configuration centralisée du logging."""

import logging
from pathlib import Path


def setup_logging(verbose: bool = False, log_file: Path | None = None) -> None:
    """Configure le logging de l'application.

    :param verbose: si vrai, affiche aussi les messages DEBUG.
    :param log_file: si fourni, écrit aussi les logs dans ce fichier.
    """
    handlers: list[logging.Handler] = [logging.StreamHandler()]
    if log_file is not None:
        handlers.append(logging.FileHandler(log_file, encoding="utf-8"))
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        handlers=handlers,
        force=True,
    )