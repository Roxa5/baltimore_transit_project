from pathlib import Path
from graph_io import load_graph
from algorithms import bfs, dfs

tiny = {
    "A": [("B", 1, "t"), ("C", 1, "t")],
    "B": [("A", 1, "t"), ("D", 1, "t")],
    "C": [("A", 1, "t"), ("D", 1, "t")],
    "D": [("B", 1, "t"), ("C", 1, "t"), ("E", 1, "t")],
    "E": [("D", 1, "t")],
}
order, parent = bfs(tiny, "A")
print("tiny graph:", order, " expected: ['A', 'B', 'C', 'D', 'E']")

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")
order, parent = bfs(adj, "V01")
print("stations reached:", len(order), "of", len(adj))

order, parent = bfs(adj, "V01")
print("stations reached:", len(order), "of", len(adj))

order, parent = dfs(tiny, "A")
print("DFS tiny:", order, " expected: ['A', 'B', 'D', 'C', 'E']")
order, parent = dfs(adj, "V01")
print("DFS stations reached:", len(order), "of", len(adj))