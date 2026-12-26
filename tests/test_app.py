"""Headless UI tests with Streamlit's AppTest."""

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from dsa_mastery.data import settings_repo
from dsa_mastery.data.settings_repo import Preferences
from dsa_mastery.modules import MODULES

APP = str(Path(__file__).resolve().parents[1] / "app.py")


def _planned_script(key):
    from dsa_mastery.views import planned

    planned.render(key, {})


def _settings_script():
    from dsa_mastery.data import settings_repo
    from dsa_mastery.data.database import database_path
    from dsa_mastery.views import settings

    settings.render(settings_repo.load(database_path()))


def test_app_starts_without_errors():
    app = AppTest.from_file(APP, default_timeout=30).run()
    assert not app.exception
    assert not app.error


def test_app_reports_broken_database(isolated_database):
    isolated_database.write_bytes(b"this is not a database" * 100)
    app = AppTest.from_file(APP, default_timeout=30).run()
    assert not app.exception
    assert "could not be opened" in app.error[0].value


@pytest.mark.parametrize("key", [m.key for m in MODULES if not m.available])
def test_planned_pages_have_no_controls(key):
    app = AppTest.from_function(_planned_script, args=(key,)).run()
    assert not app.exception
    assert len(app.button) == len(app.radio) == len(app.toggle) == 0


def test_settings_persist_and_reset(isolated_database):
    app = AppTest.from_function(_settings_script).run()
    app.radio(key="pref_theme").set_value("light").run()
    app.toggle(key="pref_reduce_motion").set_value(True).run()
    assert settings_repo.load(isolated_database) == Preferences("light", True)

    app.button[0].click().run()
    assert not app.exception
    assert settings_repo.load(isolated_database) == Preferences()
    assert app.radio(key="pref_theme").value == "dark"
