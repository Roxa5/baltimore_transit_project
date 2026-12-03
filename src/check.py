from pathlib import Path
from graph_io import load_graph

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")
print("vertices:", len(adj))
print("directed arcs:", sum(len(v) for v in adj.values()))