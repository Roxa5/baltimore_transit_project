import csv
from pathlib import Path
from graph_io import load_graph
from algorithms import dijkstra, get_path

tiny = {
    "A": [("B", 4, "t"), ("C", 1, "t")],
    "B": [("D", 1, "t")],
    "C": [("B", 2, "t"), ("D", 5, "t")],
    "D": [],
    "E": [],
}
dist, parent = dijkstra(tiny, "A")
print("A to D:", get_path(parent, "A", "D"), " expected: ['A', 'C', 'B', 'D'], total", dist["D"], "(expected 4)")
print("A to E:", get_path(parent, "A", "E"), " expected: None")
print("A to A:", get_path(parent, "A", "A"), " expected: ['A']")

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")

names = {}
with open(ROOT / "data" / "vertices.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        names[row["vertex_id"]] = row["name"]

dist, parent = dijkstra(adj, "V01")
route = get_path(parent, "V01", "V26")
print()
for v in route:
    print(v, names[v])
print("total minutes:", dist["V26"])