"""tidyup : organise automatiquement un dossier de téléchargements."""

from tidyup.categories import categorize
from tidyup.organizer import Move, organize

__version__ = "0.1.0"
__all__ = ["categorize", "organize", "Move", "__version__"]