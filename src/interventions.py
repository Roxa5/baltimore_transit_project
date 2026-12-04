import csv
from pathlib import Path
from graph_io import load_graph
from algorithms import dijkstra, undirected_projection, count_components

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")
name_to_id = {}
with open(ROOT / "data" / "vertices.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        name_to_id[row["name"]] = row["vertex_id"]

INF = float("inf")


def close_link(g, a, b):          # both directions
    a, b = name_to_id[a], name_to_id[b]
    return {u: [x for x in arcs if not ((u == a and x[0] == b) or (u == b and x[0] == a))]
            for u, arcs in g.items()}


def close_arc(g, a, b):           # one direction only: a -> b
    a, b = name_to_id[a], name_to_id[b]
    return {u: [x for x in arcs if not (u == a and x[0] == b)] for u, arcs in g.items()}


def close_station(g, w):          # station and all its links
    w = name_to_id[w]
    return {u: [x for x in arcs if x[0] != w] for u, arcs in g.items() if u != w}


def slow_link(g, a, b, extra):    # extra minutes, both directions
    a, b = name_to_id[a], name_to_id[b]
    return {u: [(v, wt + extra, m) if ((u == a and v == b) or (u == b and v == a))
                else (v, wt, m) for (v, wt, m) in arcs]
            for u, arcs in g.items()}


def all_pairs(g):
    return {s: dijkstra(g, s)[0] for s in g}


before = all_pairs(adj)


def compare(label, after_graph):
    after = all_pairs(after_graph)
    stations = sorted(after_graph)
    total = lost = 0
    extras = []
    for s in stations:
        for goal in stations:
            if s == goal:
                continue
            total += 1
            if before[s][goal] < INF and after[s][goal] == INF:
                lost += 1
            elif after[s][goal] > before[s][goal]:
                extras.append(after[s][goal] - before[s][goal])
    pieces = count_components(undirected_projection(after_graph))
    print("\n" + label)
    print(f"  pieces (undirected view): {pieces}")
    print(f"  newly unreachable ordered pairs: {lost} of {total}")
    if extras:
        print(f"  slower but still reachable: {len(extras)} pairs, "
              f"average +{sum(extras)/len(extras):.1f} min, worst +{max(extras):.1f} min")
    else:
        print("  no pair got slower")


compare("1. Close the Camden Station - Hamburg Street link (a bridge)",
        close_link(adj, "Camden Station / Camden Yards", "Hamburg Street"))
compare("2. Close the Mt. Royal / MICA station (an articulation point)",
        close_station(adj, "Mt. Royal / MICA"))
compare("3. Close the Lexington Market walking link (not a bridge)",
        close_link(adj, "Lexington Market", "LEXINGTON MARKET (METRO)"))
compare("4. Close Mt. Royal -> Penn Station in one direction only",
        close_arc(adj, "Mt. Royal / MICA", "Penn Station"))
compare("5. Add 10 minutes to Camden Station - Convention Center",
        slow_link(adj, "Camden Station / Camden Yards", "Convention Center", 10))

from algorithms import get_path

closed = close_link(adj, "Lexington Market", "LEXINGTON MARKET (METRO)")
after = all_pairs(closed)
inv = {v: k for k, v in name_to_id.items()}
gap, s, g = max((after[s][g] - before[s][g], s, g)
                for s in closed for g in closed
                if s != g and before[s][g] < INF and after[s][g] < INF)
print("\nworst pair for intervention 3:", inv[s], "->", inv[g], "+", gap, "min")
_, p_before = dijkstra(adj, s)
_, p_after = dijkstra(closed, s)
print("before:", " > ".join(inv[v] for v in get_path(p_before, s, g)))
print("after: ", " > ".join(inv[v] for v in get_path(p_after, s, g)))