import pytest

from tidyup import __version__
from tidyup.cli import main


def test_version(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_organize_dry_run(tmp_path, capsys):
    (tmp_path / "a.pdf").touch()
    assert main(["organize", "--path", str(tmp_path), "--dry-run"]) == 0
    assert "a.pdf" in capsys.readouterr().out
    assert (tmp_path / "a.pdf").exists()


def test_invalid_path_returns_error(tmp_path):
    assert main(["organize", "--path", str(tmp_path / "nope")]) == 1


def test_list_categories(capsys):
    assert main(["list-categories"]) == 0
    assert "Images" in capsys.readouterr().out