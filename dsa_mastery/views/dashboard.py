"""Home screen. Shows only facts about the app; no invented statistics."""

import streamlit as st

from dsa_mastery.modules import CURRENT_MILESTONE, MODULES, ROADMAP
from dsa_mastery.ui import components

COLUMNS = 3


def render(links: dict) -> None:
    st.html(
        '<section class="hero"><h1>Understand. Visualize. <span>Master.</span></h1>'
        "<p>A place to learn data structures and algorithms by watching them run "
        "and writing them yourself. The foundation is in place; the learning "
        "tools arrive one milestone at a time.</p></section>"
    )

    st.subheader("Sections")
    sections = [module for module in MODULES if module.key != "dashboard"]
    for start in range(0, len(sections), COLUMNS):
        columns = st.columns(COLUMNS)
        for column, module in zip(columns, sections[start : start + COLUMNS]):
            with column, st.container(key=f"card_{module.key}"):
                badge = "Available" if module.available else f"Milestone {module.milestone}"
                components.card_body(module.title, module.summary, badge, module.available)
                if links:
                    label = f"Open {module.title}" if module.available else "See the plan"
                    st.page_link(links[module.key], label=label, icon=":material/arrow_forward:")

    st.subheader("Roadmap")
    with st.container(key="card_roadmap"):
        components.rows(
            (f"Milestone {number}", text, number == CURRENT_MILESTONE)
            for number, text in ROADMAP
        )
