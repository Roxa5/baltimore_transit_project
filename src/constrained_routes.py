import csv
from pathlib import Path
from graph_io import load_graph
from algorithms import dijkstra, get_path, dijkstra_limited, get_path_limited

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")

name_to_id, id_to_name = {}, {}
with open(ROOT / "data" / "vertices.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        name_to_id[row["name"]] = row["vertex_id"]
        id_to_name[row["vertex_id"]] = row["name"]

arc = {}
with open(ROOT / "data" / "edges.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        key = (row["from_station"], row["to_station"])
        old = arc.get(key, (float("inf"), ""))
        arc[key] = min(old, (float(row["minutes"]), row["mode"]))


def describe(path):
    names = [id_to_name[v] for v in path]
    steps = list(zip(names, names[1:]))
    minutes = sum(arc[s][0] for s in steps)
    walks = sum(1 for s in steps if arc[s][1] == "walk")
    return names, minutes, walks


def run(origin, destination, limits=(0, 1, 2)):
    s, g = name_to_id[origin], name_to_id[destination]
    dist, parent = dijkstra(adj, s)
    names, minutes, walks = describe(get_path(parent, s, g))
    print(f"\n{origin} -> {destination}")
    print(f"  no limit: {dist[g]} min, {walks} walk(s), CSV recomputed {minutes}")
    for k in limits:
        d, p = dijkstra_limited(adj, s, k)
        path = get_path_limited(p, d, s, g)
        if path is None:
            print(f"  limit {k}: no route")
            continue
        names, minutes, walks = describe(path)
        best = min(v for (st, t), v in d.items() if st == g)
        print(f"  limit {k}: {best} min, {walks} walk(s), CSV recomputed {minutes}")
        print("      via:", " > ".join(names))


run("Hunt Valley", "JOHNS HOPKINS STATION (METRO)")