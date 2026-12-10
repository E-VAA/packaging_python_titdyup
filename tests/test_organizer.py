import pytest

from tidyup.organizer import organize, unique_destination


def test_organize_moves_file(tmp_path):
    (tmp_path / "photo.jpg").touch()
    organize(tmp_path)
    assert (tmp_path / "Images" / "photo.jpg").exists()
    assert not (tmp_path / "photo.jpg").exists()


def test_dry_run_moves_nothing(tmp_path):
    (tmp_path / "photo.jpg").touch()
    moves = organize(tmp_path, dry_run=True)
    assert len(moves) == 1
    assert (tmp_path / "photo.jpg").exists()
    assert not (tmp_path / "Images").exists()


def test_name_conflict_keeps_both_files(tmp_path):
    (tmp_path / "Images").mkdir()
    (tmp_path / "Images" / "photo.jpg").write_text("ancien")
    (tmp_path / "photo.jpg").write_text("nouveau")
    organize(tmp_path)
    assert (tmp_path / "Images" / "photo.jpg").read_text() == "ancien"
    assert (tmp_path / "Images" / "photo (1).jpg").read_text() == "nouveau"


def test_unique_destination_free_path(tmp_path):
    target = tmp_path / "a.txt"
    assert unique_destination(target) == target


def test_not_a_directory(tmp_path):
    with pytest.raises(NotADirectoryError):
        organize(tmp_path / "inexistant")