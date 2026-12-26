"""Honest screen for sections that are not built yet: a plan, no fake controls."""

import streamlit as st

from dsa_mastery.modules import get_module
from dsa_mastery.ui import components


def render(key: str, links: dict) -> None:
    module = get_module(key)
    components.page_header(
        module.title, module.summary, f"Not built yet. Planned for milestone {module.milestone}."
    )
    with st.container(key=f"card_plan_{module.key}"):
        st.html('<div class="card-title">What this section will include</div>')
        components.rows(("Planned", item, False) for item in module.planned)
    if links:
        st.page_link(links["dashboard"], label="Back to Dashboard", icon=":material/arrow_back:")
