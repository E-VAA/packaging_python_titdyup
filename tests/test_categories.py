from pathlib import Path

import pytest

from tidyup.categories import categorize, is_temporary


@pytest.mark.parametrize(
    "name, expected",
    [
        ("cours.pdf", "Documents"),
        ("photo.JPG", "Images"),
        ("film.mkv", "Videos"),
        ("archive.zip", "Archives"),
        ("setup.exe", "Installateurs"),
        ("sans_extension", "Autres"),
        ("bizarre.xyz", "Autres"),
    ],
)
def test_categorize(name, expected):
    assert categorize(Path(name)) == expected


def test_is_temporary():
    assert is_temporary(Path("a.crdownload"))
    assert not is_temporary(Path("a.pdf"))