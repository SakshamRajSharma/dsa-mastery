"""Appearance preferences, persisted in SQLite."""

import sqlite3

import streamlit as st

from dsa_mastery.data import settings_repo
from dsa_mastery.data.database import connect, database_path, schema_version
from dsa_mastery.data.settings_repo import Preferences
from dsa_mastery.ui import components

THEME_LABELS = {"dark": "Dark", "light": "Light"}


def _save(preferences: Preferences) -> None:
    try:
        settings_repo.save(database_path(), preferences)
    except (sqlite3.Error, OSError) as error:
        st.session_state["settings_error"] = f"Your change could not be saved: {error}"


def _on_change() -> None:
    _save(
        Preferences(
            theme=st.session_state["pref_theme"],
            reduce_motion=st.session_state["pref_reduce_motion"],
        )
    )


def _on_reset() -> None:
    defaults = Preferences()
    _save(defaults)
    st.session_state["pref_theme"] = defaults.theme
    st.session_state["pref_reduce_motion"] = defaults.reduce_motion


def render(preferences: Preferences) -> None:
    components.page_header("Settings", "Changes are saved as soon as you make them.")
    if error := st.session_state.pop("settings_error", None):
        st.error(error)

    st.session_state.setdefault("pref_theme", preferences.theme)
    st.session_state.setdefault("pref_reduce_motion", preferences.reduce_motion)

    with st.container(key="card_appearance"):
        st.radio(
            "Theme",
            options=settings_repo.THEMES,
            format_func=THEME_LABELS.get,
            key="pref_theme",
            horizontal=True,
            on_change=_on_change,
        )
        st.toggle(
            "Reduce motion",
            key="pref_reduce_motion",
            help="Turns off interface transitions and animations.",
            on_change=_on_change,
        )
        st.button("Restore defaults", on_click=_on_reset)

    with st.container(key="card_storage"):
        st.html('<div class="card-title">Local storage</div>')
        path = database_path()
        try:
            with connect(path) as connection:
                version = schema_version(connection)
        except (sqlite3.Error, OSError) as error:
            st.error(f"Database unavailable: {error}")
        else:
            st.caption(f"SQLite database, schema version {version}. Only your preferences are stored.")
            st.code(str(path), language=None, wrap_lines=True)
