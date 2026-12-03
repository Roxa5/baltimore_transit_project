from pathlib import Path
from graph_io import load_graph

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")

ids = sorted(adj)                        # fixed order, so results are repeatable
index = {v: i for i, v in enumerate(ids)}
n = len(ids)

INF = float("inf")
matrix = [[INF] * n for _ in range(n)]   # INF means "no arc here"
for u in ids:
    for v, w, mode in adj[u]:
        i, j = index[u], index[v]
        matrix[i][j] = min(matrix[i][j], w)   # if two arcs repeat, keep the smaller time

arcs = sum(len(adj[u]) for u in ids)
physical = len({frozenset((u, v)) for u in ids for v, _, _ in adj[u]})
filled = sum(1 for row in matrix for x in row if x != INF)
asym = sum(1 for i in range(n) for j in range(i + 1, n)
           if matrix[i][j] != INF and matrix[j][i] != INF
           and matrix[i][j] != matrix[j][i])

print("vertices |V|:", n)
print("directed arcs |E|:", arcs)
print("physical connections:", physical)
print("directed density:", round(arcs / (n * (n - 1)), 4))
print("undirected density:", round(physical / (n * (n - 1) / 2), 4))
print("matrix cells (n*n):", n * n)
print("matrix cells holding an arc:", filled)
print("pairs whose time differs by direction:", asym)