import csv
from pathlib import Path
from graph_io import load_graph
from algorithms import dijkstra, get_path

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")
name_to_id = {}
with open(ROOT / "data" / "vertices.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        name_to_id[row["name"]] = row["vertex_id"]

QUESTIONS = [
    ("Q1 Camden -> BWI Airport", "Camden Station / Camden Yards", "BWI Airport"),
    ("Q2 Hunt Valley -> Johns Hopkins", "Hunt Valley", "JOHNS HOPKINS STATION (METRO)"),
    ("Q3 Camden -> Owings Mills", "Camden Station / Camden Yards", "OWINGS MILLS STATION (METRO)"),
    ("Q4a Ferndale -> Penn Station", "Ferndale", "Penn Station"),
    ("Q4b Penn Station -> Ferndale", "Penn Station", "Ferndale"),
]


def transform(g, fn):
    return {u: [(v, fn(u, v, w, m), m) for (v, w, m) in arcs] for u, arcs in g.items()}


def scale_walks(g, k):
    return transform(g, lambda u, v, w, m: w * k if m == "walk" else w)


def scale_rail(g, k):
    return transform(g, lambda u, v, w, m: w * k if m != "walk" else w)


def add_wait(g, extra):
    return transform(g, lambda u, v, w, m: w + extra if m == "walk" else w)


def slow_link(g, a, b, extra):
    a, b = name_to_id[a], name_to_id[b]
    return transform(g, lambda u, v, w, m: w + extra if {u, v} == {a, b} else w)


def all_pairs(g):
    return {s: dijkstra(g, s)[0] for s in g}


base_all = all_pairs(adj)
base_routes = {}
for label, o, d in QUESTIONS:
    s, t = name_to_id[o], name_to_id[d]
    dist, parent = dijkstra(adj, s)
    base_routes[label] = (dist[t], get_path(parent, s, t))


def report(name, g2):
    after = all_pairs(g2)
    slower = [after[s][t] - base_all[s][t] for s in adj for t in adj
              if s != t and after[s][t] > base_all[s][t]]
    print("\n" + name)
    if slower:
        print(f"  pairs slower: {len(slower)} of {len(adj) * (len(adj) - 1)}, "
              f"average +{sum(slower) / len(slower):.2f} min, worst +{max(slower):.2f}")
    else:
        print("  no pair got slower")
    for label, o, d in QUESTIONS:
        s, t = name_to_id[o], name_to_id[d]
        dist, parent = dijkstra(g2, s)
        path = get_path(parent, s, t)
        b_time, b_path = base_routes[label]
        change = "same route" if path == b_path else "DIFFERENT ROUTE"
        print(f"  {label}: {b_time} -> {dist[t]:.2f} min ({dist[t] - b_time:+.2f}), {change}")


report("A. Walking times x1.5", scale_walks(adj, 1.5))
report("B. Rail times x1.10", scale_rail(adj, 1.10))
report("C. Add 4 min waiting per walk transfer", add_wait(adj, 4))
for extra in (5, 10, 20):
    report(f"Disruption: +{extra} min on Camden - Convention Center",
           slow_link(adj, "Camden Station / Camden Yards", "Convention Center", extra))

report("A2. Walking times x0.8", scale_walks(adj, 0.8))