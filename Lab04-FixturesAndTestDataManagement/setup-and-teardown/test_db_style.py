import sqlite3
import pytest


@pytest.fixture
def database():
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute("CREATE TABLE students (name TEXT)")
        yield connection
    finally:
        connection.close()


def test_database_starts_empty(database):
    result = database.execute("SELECT COUNT(*) FROM students")
    assert result.fetchone()[0] == 0


def test_add_student(database):
    database.execute("INSERT INTO students VALUES (?)", ("Lwin",))
    result = database.execute("SELECT name FROM students")
    assert result.fetchone() == ("Lwin",)
