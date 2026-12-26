"""Reusable presentational pieces. All text is HTML-escaped."""

from collections.abc import Iterable
from html import escape

import streamlit as st


def page_header(title: str, description: str, kicker: str = "") -> None:
    kicker_html = f'<div class="kicker">{escape(kicker)}</div>' if kicker else ""
    st.html(
        f'<header class="page-head">{kicker_html}<h1>{escape(title)}</h1>'
        f"<p>{escape(description)}</p></header>"
    )


def card_body(title: str, text: str, badge: str, ready: bool = False) -> None:
    tone = "badge ready" if ready else "badge"
    st.html(
        f'<span class="{tone}">{escape(badge)}</span>'
        f'<div class="card-title">{escape(title)}</div>'
        f'<div class="card-text">{escape(text)}</div>'
    )


def rows(items: Iterable[tuple[str, str, bool]]) -> None:
    """Render (label, text, is_current) rows."""
    body = "".join(
        f'<li class="{"current" if current else ""}">'
        f'<span class="step">{escape(label)}</span><span>{escape(text)}</span></li>'
        for label, text, current in items
    )
    st.html(f'<ul class="rows">{body}</ul>')
