import pytest

from dsa_mastery.modules import MODULES, ROADMAP, get_module


def test_navigation_matches_the_brief():
    assert [module.title for module in MODULES] == [
        "Dashboard", "Sorting Visualizer", "Searching Visualizer",
        "Data Structures Lab", "Graph Visualizer", "Practice Arena",
        "Analytics", "Settings",
    ]


def test_keys_and_paths_are_unique():
    assert len({module.key for module in MODULES}) == len(MODULES)
    assert len({module.url_path for module in MODULES}) == len(MODULES)


def test_unfinished_sections_are_marked_and_planned():
    assert {m.key for m in MODULES if m.available} == {"dashboard", "settings"}
    milestones = {number for number, _ in ROADMAP}
    for module in MODULES:
        assert module.milestone in milestones
        assert module.available or module.planned


def test_unknown_module():
    with pytest.raises(KeyError):
        get_module("nope")
