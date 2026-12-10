"""Interface en ligne de commande."""

import argparse
import logging
from collections.abc import Sequence
from pathlib import Path

from tidyup import __version__
from tidyup.categories import CATEGORIES, DEFAULT_CATEGORY, TEMP_EXTENSIONS
from tidyup.log import setup_logging
from tidyup.organizer import organize

logger = logging.getLogger(__name__)

DEFAULT_PATH = Path.home() / "Downloads"


def build_parser() -> argparse.ArgumentParser:
    """Construit le parseur d'arguments."""
    parser = argparse.ArgumentParser(
        prog="tidyup",
        description="Organise automatiquement le dossier de téléchargements.",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="logs détaillés")
    parser.add_argument(
        "--log-file", type=Path, help="écrit aussi les logs dans un fichier"
    )

    sub = parser.add_subparsers(dest="command", required=True)

    p_org = sub.add_parser("organize", help="range les fichiers par catégorie")
    p_org.add_argument("--path", type=Path, default=DEFAULT_PATH,
                       help="dossier à organiser (défaut : ~/Downloads)")
    p_org.add_argument("--dry-run", action="store_true",
                       help="affiche ce qui serait fait, sans rien déplacer")

    sub.add_parser("list-categories", help="affiche les catégories et extensions")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Point d'entrée de la commande ``tidyup``. Retourne un code de sortie."""
    args = build_parser().parse_args(argv)
    setup_logging(args.verbose, args.log_file)

    try:
        if args.command == "organize":
            moves = organize(args.path, dry_run=args.dry_run)
            for move in moves:
                print(f"{move.source.name} -> {move.destination.parent.name}/")
        elif args.command == "list-categories":
            for category, extensions in CATEGORIES.items():
                print(f"{category}: {' '.join(sorted(extensions))}")
            print(f"{DEFAULT_CATEGORY}: (toute autre extension)")
            print(f"Ignorés : {' '.join(sorted(TEMP_EXTENSIONS))}")
    except (NotADirectoryError, PermissionError) as exc:
        logger.error("%s", exc)
        return 1
    return 0