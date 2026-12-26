"""Entry point: streamlit run app.py"""

import sqlite3

import streamlit as st

from dsa_mastery.data import settings_repo
from dsa_mastery.data.database import database_path
from dsa_mastery.ui import theme
from dsa_mastery.views.router import build_pages


def main() -> None:
    st.set_page_config(
        page_title="DSA Mastery",
        page_icon=":material/account_tree:",
        layout="wide",
        initial_sidebar_state="auto",
    )

    storage_error = None
    try:
        preferences = settings_repo.load(database_path())
    except (sqlite3.Error, OSError) as error:
        preferences = settings_repo.Preferences()
        storage_error = str(error)

    if theme.sync_streamlit_theme(preferences.theme):
        st.rerun()
    theme.inject_css(preferences.theme, preferences.reduce_motion)

    page = st.navigation(build_pages(preferences))
    theme.sidebar_brand()

    if storage_error:
        st.error(
            "The local database could not be opened, so default settings are in use. "
            f"Details: {storage_error}"
        )
    page.run()


main()
