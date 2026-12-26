# DSA Mastery

**Understand. Visualize. Master.** A Streamlit app for learning, visualizing and practising data structures and algorithms.

Current state: **milestone 1 of 8 (foundation)**.

## Run

Requires Python 3.12 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Run from the repository root so Streamlit picks up `.streamlit/config.toml`.

## Test

```bash
pytest
```

Tests use temporary databases and never touch your own data.

## Structure

- `app.py`: entry point, preferences, theme and navigation
- `dsa_mastery/modules.py`: sections, status and roadmap
- `dsa_mastery/data/`: SQLite connection, migrations and preferences
- `dsa_mastery/ui/`: design system, components and themes
- `dsa_mastery/views/`: dashboard, settings and planned-section screens
- `tests/`: automated tests

## Data

Preferences are stored locally in `data/dsa_mastery.db`. Set `DSA_MASTERY_DB` to use another path. No account or cloud database is required.

## Roadmap

| Milestone | Feature |
|---|---|
| 1 | Foundation: structure, design system, navigation, settings |
| 2 | Sorting visualizer |
| 3 | Searching visualizer |
| 4 | Data structures lab |
| 5 | Graph algorithms |
| 6 | Practice arena with sandboxed execution |
| 7 | Persistent progress and analytics |
| 8 | Educational content and final polish |

The later sections are currently planned placeholders, not implemented tools. No activity statistics are fabricated.
