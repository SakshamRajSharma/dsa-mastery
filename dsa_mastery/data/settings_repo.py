"""Read and write user preferences."""

from dataclasses import dataclass
from pathlib import Path

from dsa_mastery.data.database import connect

THEMES = ("dark", "light")


@dataclass(frozen=True)
class Preferences:
    theme: str = "dark"
    reduce_motion: bool = False

    def __post_init__(self) -> None:
        if self.theme not in THEMES:
            raise ValueError(f"Unknown theme: {self.theme!r}")


def load(path: Path) -> Preferences:
    """Return stored preferences, ignoring values that are not valid."""
    with connect(path) as connection:
        stored = dict(connection.execute("SELECT key, value FROM settings"))
    theme = stored.get("theme")
    return Preferences(
        theme=theme if theme in THEMES else "dark",
        reduce_motion=stored.get("reduce_motion") == "1",
    )


def save(path: Path, preferences: Preferences) -> None:
    rows = [
        ("theme", preferences.theme),
        ("reduce_motion", "1" if preferences.reduce_motion else "0"),
    ]
    with connect(path) as connection:
        connection.executemany(
            "INSERT INTO settings (key, value) VALUES (?, ?) "
            "ON CONFLICT(key) DO UPDATE SET "
            "value = excluded.value, updated_at = CURRENT_TIMESTAMP",
            rows,
        )
