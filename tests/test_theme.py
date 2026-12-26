import tomllib
from pathlib import Path

import pytest

from dsa_mastery.ui import theme

CONFIG = Path(__file__).resolve().parents[1] / ".streamlit" / "config.toml"


def _luminance(colour: str) -> float:
    channels = [int(colour[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def _contrast(first: str, second: str) -> float:
    high, low = sorted((_luminance(first), _luminance(second)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def test_dark_palette_matches_the_brief():
    assert (
        theme.DARK.background, theme.DARK.background_secondary, theme.DARK.card,
        theme.DARK.accent, theme.DARK.accent_secondary, theme.DARK.text,
        theme.DARK.text_muted, theme.DARK.border,
    ) == (
        "#0B0D12", "#141821", "#191F2B", "#579BFF", "#9B8CFF", "#F5F7FA",
        "#929AAA", "#293140",
    )


def test_config_file_matches_dark_palette():
    config = tomllib.loads(CONFIG.read_text())["theme"]
    for option, value in theme.streamlit_theme_options("dark").items():
        node = config
        for part in option.split(".")[1:]:
            node = node[part]
        assert node == value, option


@pytest.mark.parametrize("name", ["dark", "light"])
def test_text_contrast_meets_wcag_aa(name):
    palette = theme.PALETTES[name]
    for surface in (palette.background, palette.background_secondary, palette.card):
        assert _contrast(palette.text, surface) >= 4.5
        assert _contrast(palette.text_muted, surface) >= 4.5
    assert _contrast(palette.on_accent, palette.accent) >= 4.5


def test_css_carries_tokens_and_motion_preference():
    assert "--card: #191F2B;" in theme.build_css("dark", False)
    assert "--card: #FFFFFF;" in theme.build_css("light", False)
    assert "animation: none" not in theme.build_css("dark", False)
    assert "animation: none" in theme.build_css("dark", True)
