import csv
from pathlib import Path
from graph_io import load_graph
from algorithms import dijkstra

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")
names = {}
with open(ROOT / "data" / "vertices.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        names[row["vertex_id"]] = row["name"]

ids = sorted(adj)
dist = {s: dijkstra(adj, s)[0] for s in ids}
pairs = [(abs(dist[s][g] - dist[g][s]), s, g) for s in ids for g in ids if s < g]
pairs.sort(reverse=True)
for gap, s, g in pairs[:8]:
    print(names[s], "->", names[g], ":", dist[s][g], "  |  back:", dist[g][s], "  | gap:", round(gap, 1))