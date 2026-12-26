import pytest
import streamlit as st

from dsa_mastery.data.database import DB_ENV_VAR
from dsa_mastery.ui import theme


@pytest.fixture(autouse=True)
def isolated_database(tmp_path, monkeypatch):
    """Every test gets its own database, never the learner's real one."""
    path = tmp_path / "test.db"
    monkeypatch.setenv(DB_ENV_VAR, str(path))
    yield path
    # Theme options are process-wide, so put the defaults back.
    for option, value in theme.streamlit_theme_options("dark").items():
        st._config.set_option(option, value)
