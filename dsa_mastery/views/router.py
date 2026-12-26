"""Turn the module registry into Streamlit's grouped sidebar navigation."""

from functools import partial

import streamlit as st
from streamlit.navigation.page import StreamlitPage

from dsa_mastery.data.settings_repo import Preferences
from dsa_mastery.modules import MODULES
from dsa_mastery.views import dashboard, planned, settings


def build_pages(preferences: Preferences) -> dict[str, list[StreamlitPage]]:
    links: dict[str, StreamlitPage] = {}
    groups: dict[str, list[StreamlitPage]] = {}

    for module in MODULES:
        if module.key == "dashboard":
            render = partial(dashboard.render, links)
        elif module.key == "settings":
            render = partial(settings.render, preferences)
        else:
            render = partial(planned.render, module.key, links)

        is_home = module.key == "dashboard"
        page = st.Page(
            render,
            title=module.title,
            icon=module.icon,
            url_path=None if is_home else module.url_path,
            default=is_home,
        )
        links[module.key] = page
        groups.setdefault(module.group, []).append(page)

    return groups
