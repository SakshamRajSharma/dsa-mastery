import pytest

from dsa_mastery.data import settings_repo
from dsa_mastery.data.database import connect
from dsa_mastery.data.settings_repo import Preferences


def test_dark_is_the_default(isolated_database):
    assert settings_repo.load(isolated_database) == Preferences("dark", False)


def test_round_trip_and_overwrite(isolated_database):
    settings_repo.save(isolated_database, Preferences("light", True))
    assert settings_repo.load(isolated_database) == Preferences("light", True)
    settings_repo.save(isolated_database, Preferences("dark", False))
    assert settings_repo.load(isolated_database) == Preferences("dark", False)


def test_invalid_stored_value_falls_back(isolated_database):
    with connect(isolated_database) as connection:
        connection.execute("INSERT INTO settings (key, value) VALUES ('theme', 'neon')")
    assert settings_repo.load(isolated_database).theme == "dark"


def test_rejects_unknown_theme():
    with pytest.raises(ValueError):
        Preferences(theme="neon")
