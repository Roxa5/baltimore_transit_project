import csv
from pathlib import Path
from graph_io import load_graph
from algorithms import (undirected_projection, find_bridges_and_articulation,
                        count_components, without_link, without_station)

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")
names = {}
with open(ROOT / "data" / "vertices.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        names[row["vertex_id"]] = row["name"]

proj = undirected_projection(adj)
bridges, arts = find_bridges_and_articulation(proj)
base = count_components(proj)
print("pieces in the network:", base)

print("bridges found:", len(bridges))
for u, v in bridges:
    print("  ", names[u], "--", names[v])

print("articulation points found:", len(arts))
for a in arts:
    print("  ", names[a])

links = sorted({(u, v) for u in proj for v in proj[u] if u < v})
bad_links = sum(1 for u, v in links
                if (count_components(without_link(proj, u, v)) > base) != ((u, v) in bridges))
bad_stations = sum(1 for w in sorted(proj)
                   if (count_components(without_station(proj, w)) > base) != (w in arts))
print("links where the two methods disagree:", bad_links, "(want 0)")
print("stations where the two methods disagree:", bad_stations, "(want 0)")