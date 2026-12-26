"""Colour tokens and theme application."""

from dataclasses import asdict, dataclass
from pathlib import Path

import streamlit as st


@dataclass(frozen=True)
class Palette:
    background: str
    background_secondary: str
    card: str
    accent: str
    accent_secondary: str
    text: str
    text_muted: str
    border: str
    on_accent: str


DARK = Palette(
    background="#0B0D12",
    background_secondary="#141821",
    card="#191F2B",
    accent="#579BFF",
    accent_secondary="#9B8CFF",
    text="#F5F7FA",
    text_muted="#929AAA",
    border="#293140",
    on_accent="#0B0D12",
)

LIGHT = Palette(
    background="#F5F6FA",
    background_secondary="#ECEEF4",
    card="#FFFFFF",
    accent="#1763D6",
    accent_secondary="#6250D6",
    text="#141821",
    text_muted="#565E70",
    border="#D8DCE6",
    on_accent="#FFFFFF",
)

PALETTES = {"dark": DARK, "light": LIGHT}
STYLESHEET = Path(__file__).with_name("styles.css")


def streamlit_theme_options(name: str) -> dict[str, str]:
    palette = PALETTES[name]
    return {
        "theme.base": name,
        "theme.primaryColor": palette.accent,
        "theme.backgroundColor": palette.background,
        "theme.secondaryBackgroundColor": palette.background_secondary,
        "theme.textColor": palette.text,
        "theme.borderColor": palette.border,
        "theme.sidebar.backgroundColor": palette.background_secondary,
    }


def sync_streamlit_theme(name: str) -> bool:
    """Point Streamlit's native widget theme at the chosen palette.

    Returns True when something changed and the page must rerun. Streamlit has
    no public API for this, so it uses the config module (the version is pinned).
    Theme config is process-wide, which matches the app-wide setting stored in
    SQLite for this single-learner, local application.
    """
    changed = False
    for option, value in streamlit_theme_options(name).items():
        if st.get_option(option) != value:
            st._config.set_option(option, value)
            changed = True
    return changed


def css_variables(name: str) -> str:
    declarations = "".join(
        f"--{key.replace('_', '-')}: {value};"
        for key, value in asdict(PALETTES[name]).items()
    )
    return f":root {{ color-scheme: {name}; {declarations} }}"


def build_css(name: str, reduce_motion: bool) -> str:
    css = css_variables(name) + STYLESHEET.read_text(encoding="utf-8")
    if reduce_motion:
        css += "*, *::before, *::after { animation: none !important; transition: none !important; }"
    return css


def inject_css(name: str, reduce_motion: bool) -> None:
    st.html(f"<style>{build_css(name, reduce_motion)}</style>")


def sidebar_brand() -> None:
    st.sidebar.html(
        '<div class="brand-foot"><strong>DSA Mastery</strong>'
        "<span>Understand. Visualize. Master.</span></div>"
    )
