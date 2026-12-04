from pathlib import Path
from graph_io import load_graph
from algorithms import dijkstra_limited

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")

for k in (0, 1, 2):
    unreachable = 0
    for s in sorted(adj):
        d, _ = dijkstra_limited(adj, s, k)
        reached = {station for (station, t) in d}
        unreachable += len(adj) - len(reached)
    print("limit", k, ": unreachable ordered pairs:", unreachable)