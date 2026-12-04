from algorithms import dijkstra_limited

g = {
    "A": [("B", 1, "walk"), ("C", 5, "rail")],
    "B": [("C", 1, "walk")],
    "C": [],
}
dist, parent = dijkstra_limited(g, "A", 0)
print("limit 0, to C:", min((d for (s, t), d in dist.items() if s == "C"), default="no route"), " expected 5")
dist, parent = dijkstra_limited(g, "A", 2)
print("limit 2, to C:", min((d for (s, t), d in dist.items() if s == "C"), default="no route"), " expected 2")
dist, parent = dijkstra_limited(g, "A", 1)
print("limit 1, to C:", min((d for (s, t), d in dist.items() if s == "C"), default="no route"), " expected 5")

from algorithms import get_path_limited

for limit, expected in ((0, ["A", "C"]), (1, ["A", "C"]), (2, ["A", "B", "C"])):
    d, p = dijkstra_limited(g, "A", limit)
    print("limit", limit, ":", get_path_limited(p, d, "A", "C"), " expected", expected)