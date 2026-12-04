import csv
from pathlib import Path
from graph_io import load_graph
from algorithms import dijkstra, bfs, get_path

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")

name_to_id, id_to_name = {}, {}
with open(ROOT / "data" / "vertices.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        name_to_id[row["name"]] = row["vertex_id"]
        id_to_name[row["vertex_id"]] = row["name"]


def minutes(path):
    return sum(min(w for v, w, m in adj[a] if v == b) for a, b in zip(path, path[1:]))


def compare(origin, destination):
    s, g = name_to_id[origin], name_to_id[destination]
    _, bfs_parent = bfs(adj, s)
    dist, dij_parent = dijkstra(adj, s)
    for label, path in (("FEWEST STOPS (BFS)", get_path(bfs_parent, s, g)),
                        ("FASTEST (Dijkstra)", get_path(dij_parent, s, g))):
        print("\n" + label, "-", len(path) - 1, "hops,", minutes(path), "min")
        for v in path:
            print("   ", id_to_name[v])


compare("Camden Station / Camden Yards", "OWINGS MILLS STATION (METRO)")