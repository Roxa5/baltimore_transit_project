from pathlib import Path
from graph_io import load_graph
from algorithms import undirected_projection

messy = {
    "A": [("B", 3, "bus"), ("B", 5, "rail"), ("A", 1, "walk")],
    "B": [("A", 3, "bus")],
    "C": [("B", 2, "bus")],
}
print(undirected_projection(messy))
print("expected: {'A': ['B'], 'B': ['A', 'C'], 'C': ['B']}")

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")
proj = undirected_projection(adj)
print("stations:", len(proj))
print("physical links:", sum(len(v) for v in proj.values()) // 2, "(expected 50)")