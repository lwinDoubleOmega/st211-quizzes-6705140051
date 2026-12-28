import pytest


@pytest.fixture
def notes_file(tmp_path):
    file = tmp_path / "notes.txt"
    file.write_text("Lab 04", encoding="utf-8")
    print("Created notes.txt")
    yield file
    file.unlink()
    print("Removed notes.txt")


def test_notes_file_exists(notes_file):
    assert notes_file.is_file()


def test_read_notes(notes_file):
    assert notes_file.read_text(encoding="utf-8") == "Lab 04"
