from pathlib import Path
from graph_io import load_graph
from algorithms import dijkstra

tiny = {
    "A": [("B", 4, "t"), ("C", 1, "t")],
    "B": [("D", 1, "t")],
    "C": [("B", 2, "t"), ("D", 5, "t")],
    "D": [],
    "E": [],
}
dist, parent = dijkstra(tiny, "A")
print("tiny dist:", dist)
print("expected: A=0, B=3, C=1, D=4, E=inf")
print("tiny parent:", parent)
print("expected: C from A, B from C, D from B")

bad = {"A": [("B", -1, "t")], "B": []}
try:
    dijkstra(bad, "A")
    print("negative weight: NOT caught (problem)")
except ValueError:
    print("negative weight: caught, good")

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")
dist, parent = dijkstra(adj, "V01")
print("reachable:", sum(1 for d in dist.values() if d != float("inf")), "of", len(adj))
print("longest trip from V01 (minutes):", max(dist.values()))