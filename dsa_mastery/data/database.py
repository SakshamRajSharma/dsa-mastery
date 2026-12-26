"""SQLite connection handling and schema migrations."""

import os
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

DB_ENV_VAR = "DSA_MASTERY_DB"
DEFAULT_PATH = Path(__file__).resolve().parents[2] / "data" / "dsa_mastery.db"

MIGRATIONS: tuple[str, ...] = (
    """
    CREATE TABLE settings (
        key        TEXT PRIMARY KEY,
        value      TEXT NOT NULL,
        updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
    )
    """,
)


def database_path() -> Path:
    override = os.environ.get(DB_ENV_VAR)
    return Path(override) if override else DEFAULT_PATH


@contextmanager
def connect(path: Path) -> Iterator[sqlite3.Connection]:
    """Open a migrated database; commit on success, roll back on error."""
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path, timeout=5)
    try:
        connection.execute("PRAGMA foreign_keys = ON")
        migrate(connection)
        with connection:
            yield connection
    finally:
        connection.close()


def schema_version(connection: sqlite3.Connection) -> int:
    return connection.execute("PRAGMA user_version").fetchone()[0]


def migrate(connection: sqlite3.Connection) -> None:
    if schema_version(connection) == len(MIGRATIONS):
        return
    connection.execute("BEGIN IMMEDIATE")
    try:
        version = schema_version(connection)
        if version > len(MIGRATIONS):
            raise sqlite3.DatabaseError(
                "This database was created by a newer version of DSA Mastery."
            )
        for number, statement in enumerate(MIGRATIONS[version:], start=version + 1):
            connection.execute(statement)
            connection.execute(f"PRAGMA user_version = {number}")
        connection.commit()
    except BaseException:
        connection.rollback()
        raise
