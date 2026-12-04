import csv
from pathlib import Path
from graph_io import load_graph
from algorithms import dijkstra, bfs, get_path

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")

names = {}
with open(ROOT / "data" / "vertices.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        names[row["vertex_id"]] = row["name"]

ids = sorted(adj)
dist_from, path_dij, path_bfs = {}, {}, {}
for s in ids:
    d, p = dijkstra(adj, s)
    _, bp = bfs(adj, s)
    dist_from[s] = d
    for g in ids:
        if g != s:
            path_dij[(s, g)] = get_path(p, s, g)
            path_bfs[(s, g)] = get_path(bp, s, g)


def modes_on(path):
    result = []
    for a, b in zip(path, path[1:]):
        for v, w, mode in adj[a]:
            if v == b:
                result.append(mode)
                break
    return result


def show(title, pairs, limit=6):
    print("\n==", title, "(", len(pairs), "pairs found )")
    for s, g in pairs[:limit]:
        print("  ", names[s], "->", names[g], ":", dist_from[s][g], "min")


one_line, with_walk, hops_differ, asym = [], [], [], []
for (s, g), path in path_dij.items():
    if path is None:
        continue
    m = modes_on(path)
    if len(m) >= 6 and len(set(m)) == 1 and m[0] != "walk":
        one_line.append((s, g))
    if "walk" in m:
        with_walk.append((s, g))
    if path_bfs[(s, g)] is not None and len(path_bfs[(s, g)]) < len(path): 
        hops_differ.append((s, g))
    if s < g and dist_from[s][g] != dist_from[g][s]:
        asym.append((s, g))

show("stays on one line, 6+ hops", one_line)
show("uses a walking transfer", with_walk)
show("fewest stops is NOT the fastest route", hops_differ)
show("time differs by direction", asym)