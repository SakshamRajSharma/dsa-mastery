"""Single source of truth for the app's sections and delivery status."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Module:
    key: str
    title: str
    icon: str
    group: str
    summary: str
    milestone: int
    available: bool = False
    planned: tuple[str, ...] = ()

    @property
    def url_path(self) -> str:
        return self.key.replace("_", "-")


CURRENT_MILESTONE = 1

MODULES: tuple[Module, ...] = (
    Module("dashboard", "Dashboard", ":material/space_dashboard:", "Overview",
           "Your starting point and the project roadmap.", 1, available=True),
    Module("sorting", "Sorting Visualizer", ":material/bar_chart:", "Visualize",
           "Watch sorting algorithms work, one comparison and swap at a time.", 2,
           planned=("Bubble, selection, insertion, merge, quick and heap sort in pure Python",
                    "Step-by-step playback with comparisons and writes highlighted",
                    "Your own input or generated data", "Complexity notes and explanations")),
    Module("searching", "Searching Visualizer", ":material/search:", "Visualize",
           "See how a search narrows down where the answer can be.", 3,
           planned=("Linear, binary, jump and interpolation search",
                    "Visible search bounds and probe positions",
                    "Clear handling of unsorted input and missing values")),
    Module("data_structures", "Data Structures Lab", ":material/data_object:", "Visualize",
           "Build structures by hand and see each operation change them.", 4,
           planned=("Stack, queue, linked list, hash table, binary search tree and heap",
                    "Interactive insert, delete and lookup", "Operation costs shown next to each action")),
    Module("graphs", "Graph Visualizer", ":material/hub:", "Visualize",
           "Explore traversal and shortest paths on graphs you define.", 5,
           planned=("Breadth-first and depth-first search",
                    "Dijkstra, topological sort and minimum spanning trees",
                    "Editable weighted and directed graphs")),
    Module("practice", "Practice Arena", ":material/code:", "Practise",
           "Solve original Python problems and check them against tests.", 6,
           planned=("Curated original problems with difficulty and topic filters",
                    "Code execution in an isolated process with time and resource limits",
                    "Test results and saved submissions")),
    Module("analytics", "Analytics", ":material/monitoring:", "Practise",
           "Charts built only from activity you have actually recorded.", 7,
           planned=("Persistent progress for lessons and problems",
                    "Activity over time and strength by topic",
                    "Empty states until there is real data")),
    Module("settings", "Settings", ":material/settings:", "Preferences",
           "Appearance and local storage.", 1, available=True),
)

ROADMAP: tuple[tuple[int, str], ...] = (
    (1, "Foundation: project structure, design system, navigation, settings"),
    (2, "Sorting visualizer"),
    (3, "Searching visualizer"),
    (4, "Data structures lab"),
    (5, "Graph algorithms"),
    (6, "Practice arena with sandboxed execution"),
    (7, "Persistent progress and analytics"),
    (8, "Educational content and final polish"),
)


def get_module(key: str) -> Module:
    for module in MODULES:
        if module.key == key:
            return module
    raise KeyError(key)
