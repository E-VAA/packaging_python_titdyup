"""Association extension -> catégorie."""

from pathlib import Path

CATEGORIES: dict[str, set[str]] = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".heic"},
    "Documents": {".pdf", ".doc", ".docx", ".odt", ".txt", ".md", ".rtf",
                  ".xls", ".xlsx", ".csv", ".ppt", ".pptx"},
    "Videos": {".mp4", ".mkv", ".avi", ".mov", ".webm"},
    "Audio": {".mp3", ".wav", ".flac", ".ogg", ".m4a"},
    "Archives": {".zip", ".tar", ".gz", ".tgz", ".bz2", ".7z", ".rar"},
    "Code": {".py", ".js", ".html", ".css", ".java", ".c", ".cpp", ".json", ".ipynb"},
    "Installateurs": {".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm", ".appimage"},
}

DEFAULT_CATEGORY = "Autres"

#: Extensions de fichiers en cours de téléchargement : on ne les touche pas.
TEMP_EXTENSIONS: set[str] = {".crdownload", ".part", ".tmp", ".download"}


def categorize(path: Path) -> str:
    """Retourne la catégorie d'un fichier d'après son extension.

    >>> categorize(Path("rapport.pdf"))
    'Documents'
    >>> categorize(Path("PHOTO.JPG"))
    'Images'
    >>> categorize(Path("inconnu.xyz"))
    'Autres'
    """
    suffix = Path(path).suffix.lower()
    for category, extensions in CATEGORIES.items():
        if suffix in extensions:
            return category
    return DEFAULT_CATEGORY


def is_temporary(path: Path) -> bool:
    """Indique si le fichier est un téléchargement en cours.

    >>> is_temporary(Path("film.mp4.crdownload"))
    True
    >>> is_temporary(Path("film.mp4"))
    False
    """
    return Path(path).suffix.lower() in TEMP_EXTENSIONS