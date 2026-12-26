import sqlite3

import pytest

from dsa_mastery.data import database


def test_creates_parent_folder_and_migrates(tmp_path):
    path = tmp_path / "nested" / "app.db"
    with database.connect(path) as connection:
        assert database.schema_version(connection) == len(database.MIGRATIONS)
    assert path.exists()


def test_reopening_does_not_rerun_migrations(tmp_path):
    path = tmp_path / "app.db"
    for _ in range(3):
        with database.connect(path) as connection:
            assert database.schema_version(connection) == len(database.MIGRATIONS)


def test_error_rolls_back(tmp_path):
    path = tmp_path / "app.db"
    with pytest.raises(RuntimeError):
        with database.connect(path) as connection:
            connection.execute("INSERT INTO settings (key, value) VALUES ('a', 'b')")
            raise RuntimeError("boom")
    with database.connect(path) as connection:
        assert connection.execute("SELECT COUNT(*) FROM settings").fetchone()[0] == 0


def test_refuses_a_newer_schema(tmp_path):
    path = tmp_path / "app.db"
    raw = sqlite3.connect(path)
    raw.execute("PRAGMA user_version = 999")
    raw.close()
    with pytest.raises(sqlite3.DatabaseError):
        with database.connect(path):
            pass


def test_environment_override(isolated_database):
    assert database.database_path() == isolated_database
