import csv
from pathlib import Path
from graph_io import load_graph
from algorithms import dijkstra_limited

ROOT = Path(__file__).resolve().parent.parent
adj = load_graph(ROOT / "data" / "vertices.csv", ROOT / "data" / "edges.csv")
names = {}
with open(ROOT / "data" / "vertices.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        names[row["vertex_id"]] = row["name"]

INF = float("inf")


def best_times(s, k):
    d, _ = dijkstra_limited(adj, s, k)
    out = {}
    for (station, t), v in d.items():
        out[station] = min(v, out.get(station, INF))
    return out


one_beats_zero, two_beats_one = [], []
for s in sorted(adj):
    b0, b1, b2 = best_times(s, 0), best_times(s, 1), best_times(s, 2)
    for g in sorted(adj):
        if g == s:
            continue
        t0, t1, t2 = b0.get(g, INF), b1.get(g, INF), b2.get(g, INF)
        if t0 < INF and t1 < t0:
            one_beats_zero.append((t0 - t1, s, g, t0, t1))
        if t1 < INF and t2 < t1:
            two_beats_one.append((t1 - t2, s, g, t1, t2))


def show(title, rows):
    print("\n==", title, "(", len(rows), "pairs )")
    for gap, s, g, a, b in sorted(rows, reverse=True)[:6]:
        print("  ", names[s], "->", names[g], ":", a, "min  vs  ", b, "min")


show("1 transfer beats 0 transfers", one_beats_zero)
show("2 transfers beat 1 transfer", two_beats_one)