import csv
from pathlib import Path
from graph_io import load_graph
from algorithms import dijkstra, get_path

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")

name_to_id, id_to_name = {}, {}
with open(ROOT / "data" / "vertices.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        name_to_id[row["name"]] = row["vertex_id"]
        id_to_name[row["vertex_id"]] = row["name"]

# minutes read straight from the CSV, not through load_graph, so it's an independent check
arc_minutes = {}
with open(ROOT / "data" / "edges.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        key = (row["from_station"], row["to_station"])
        arc_minutes[key] = min(float(row["minutes"]), arc_minutes.get(key, float("inf")))


def route(origin, destination):
    start, goal = name_to_id[origin], name_to_id[destination]
    dist, parent = dijkstra(adj, start)
    path = get_path(parent, start, goal)
    if path is None:
        print(origin, "->", destination, ": no route")
        return
    names = [id_to_name[v] for v in path]
    recomputed = sum(arc_minutes[(a, b)] for a, b in zip(names, names[1:]))
    print(origin, "->", destination)
    for n in names:
        print("   ", n)
    print("dijkstra total:", dist[goal], "  recomputed from CSV:", recomputed)


if __name__ == "__main__":
        route("Ferndale", "Penn Station")
        route("Penn Station", "Ferndale")
        route("Camden Station / Camden Yards", "BWI Airport")