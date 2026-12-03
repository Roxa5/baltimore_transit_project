import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from algorithms import (dijkstra, get_path, undirected_projection,
                        find_bridges_and_articulation, count_components,
                        without_link, without_station)
from oracle import brute_force_shortest

def random_graph(seed):
    rng = random.Random(seed)
    n = rng.randint(4, 7)
    names = [f"S{i}" for i in range(n)]
    graph = {name: [] for name in names}
    for u in names:
        for v in names:
            if u != v and rng.random() < 0.3:
                graph[u].append((v, rng.randint(0, 9), "t"))
    return graph



from algorithms import dijkstra, get_path

def get_path(parent, start, goal):
    if goal == start:
        return [start]
    if goal not in parent:
        return None
    path = [goal]
    current = goal
    while current != start:
        current = parent[current]
        path.append(current)
    path.reverse()
    return path

def test_cheaper_detour():
    # direct A->B costs 4, but A->C->B costs 1 + 2 = 3
    graph = {
        "A": [("B", 4, "t"), ("C", 1, "t")],
        "B": [("D", 1, "t")],
        "C": [("B", 2, "t"), ("D", 5, "t")],
        "D": [],
    }
    dist, parent = dijkstra(graph, "A")
    assert dist["D"] == 4
    assert get_path(parent, "A", "D") == ["A", "C", "B", "D"]


def test_unreachable_station():
    # C has no incoming arcs, so it can't be reached from A
    graph = {
        "A": [("B", 2, "t")],
        "B": [],
        "C": [("B", 1, "t")],
    }
    dist, parent = dijkstra(graph, "A")
    assert dist["A"] == 0
    assert dist["B"] == 2
    assert dist["C"] == math.inf
    assert get_path(parent, "A", "C") is None


def test_zero_weight_arc():
    graph = {
        "A": [("B", 0, "t"), ("C", 5, "t")],
        "B": [("C", 2, "t")],
        "C": [("D", 1, "t")],
        "D": [],
    }
    dist, parent = dijkstra(graph, "A")
    assert dist["A"] == 0
    assert dist["B"] == 0
    assert dist["C"] == 2
    assert dist["D"] == 3
    assert get_path(parent, "A", "D") == ["A", "B", "C", "D"]

def test_tie_break():
    # A->B->D and A->C->D both cost 3; first parent to reach D wins
    graph = {
        "A": [("B", 1, "t"), ("C", 1, "t")],
        "B": [("D", 2, "t")],
        "C": [("D", 2, "t")],
        "D": [],
    }
    dist, parent = dijkstra(graph, "A")
    assert dist["D"] == 3
    assert get_path(parent, "A", "D") == ["A", "B", "D"]

def test_oracle_agrees():
    graph = {
        "A": [("B", 4, "t"), ("C", 1, "t")],
        "B": [("D", 1, "t")],
        "C": [("B", 2, "t"), ("D", 5, "t")],
        "D": [],
        "E": [],
    }
    dist, parent = dijkstra(graph, "A")
    for goal in graph:
        assert dist[goal] == brute_force_shortest(graph, "A", goal)

def test_random_cuts():
    for seed in range(25):
        graph = random_graph(seed)
        proj = undirected_projection(graph)
        bridges, arts = find_bridges_and_articulation(proj)
        base = count_components(proj)

        # normalize in case bridges are stored as frozensets or unordered pairs
        bridge_set = {tuple(sorted(b)) for b in bridges}

        links = sorted({(u, v) for u in proj for v in proj[u] if u < v})
        for (u, v) in links:
            is_cut = count_components(without_link(proj, u, v)) > base
            assert is_cut == ((u, v) in bridge_set), \
                f"seed {seed}: link ({u}, {v}) cut={is_cut}, in bridges={(u, v) in bridge_set}"

        for w in sorted(proj):
            is_cut = count_components(without_station(proj, w)) > base
            assert is_cut == (w in arts), \
                f"seed {seed}: station {w} cut={is_cut}, in arts={w in arts}"

def test_random_graphs_vs_oracle():
    for seed in range(50):
        graph = random_graph(seed)
        dist, parent = dijkstra(graph, "S0")
        for goal in graph:
            expected = brute_force_shortest(graph, "S0", goal)
            assert dist[goal] == expected, \
                f"seed {seed}: S0 -> {goal} dijkstra={dist[goal]}, oracle={expected}"

def test_adding_arc_never_hurts():
    for seed in range(25):
        graph = random_graph(seed)
        before, _ = dijkstra(graph, "S0")

        bigger = {u: list(arcs) for u, arcs in graph.items()}

        rng = random.Random(seed + 1000)
        names = sorted(graph)
        u = rng.choice(names)
        v = rng.choice(names)
        while v == u:
            v = rng.choice(names)
        weight = rng.randint(0, 9)
        bigger[u].append((v, weight, "t"))

        after, _ = dijkstra(bigger, "S0")
        for s in graph:
            assert after[s] <= before[s], f"seed {seed}, station {s}"

def test_scaling_scales_distances():
    for seed in range(25):
        graph = random_graph(seed)
        before, _ = dijkstra(graph, "S0")

        k = 2 + seed % 4
        scaled = {
            u: [(v, w * k, mode) for (v, w, mode) in arcs]
            for u, arcs in graph.items()
        }

        after, _ = dijkstra(scaled, "S0")
        for s in graph:
            assert after[s] == k * before[s], f"seed {seed}, k {k}, station {s}"

def test_removing_arc_never_helps():
    for seed in range(25):
        graph = random_graph(seed)
        before, _ = dijkstra(graph, "S0")

        with_arcs = sorted(u for u in graph if graph[u])
        if not with_arcs:
            continue

        rng = random.Random(seed + 2000)
        u = rng.choice(with_arcs)
        index = rng.randrange(len(graph[u]))

        smaller = {x: list(arcs) for x, arcs in graph.items()}
        del smaller[u][index]

        after, _ = dijkstra(smaller, "S0")
        for s in graph:
            assert after[s] >= before[s], f"seed {seed}, station {s}"

def test_bridges_tiny():
    graph = {
        "A": ["B"],
        "B": ["A", "C", "D"],
        "C": ["B", "D"],
        "D": ["B", "C", "E"],
        "E": ["D"],
    }
    result = find_bridges_and_articulation(graph)
    assert result == ([('A', 'B'), ('D', 'E')], ['B', 'D'])

def test_projection_collapses_parallel_and_loops():
    messy = {
        "A": [("B", 3, "bus"), ("B", 5, "rail"), ("A", 1, "walk")],
        "B": [("A", 3, "bus")],
        "C": [("B", 2, "bus")],
    }
    result = undirected_projection(messy)
    assert result == {'A': ['B'], 'B': ['A', 'C'], 'C': ['B']}

def test_negative_weight_rejected():
    graph = {"A": [("B", -1, "t")], "B": []}
    try:
        dijkstra(graph, "A")
    except ValueError:
        pass
    else:
        assert False, "negative weight was not rejected"

def test_bridges_disconnected():
    # two separate pieces: A-B, and C-D-E
    proj = {"A": ["B"], "B": ["A"],
            "C": ["D"], "D": ["C", "E"], "E": ["D"]}
    bridges, arts = find_bridges_and_articulation(proj)
    # every edge is a bridge (no cycles); D is the only cut vertex
    assert sorted(tuple(sorted(b)) for b in bridges) == [('A', 'B'), ('C', 'D'), ('D', 'E')]
    assert sorted(arts) == ['D']
    
# NEW TESTS GO ABOVE THIS LINE


if __name__ == "__main__":
    test_cheaper_detour()
    test_unreachable_station()
    test_zero_weight_arc()
    test_tie_break()
    test_oracle_agrees()
    test_random_graphs_vs_oracle()
    test_random_cuts()
    test_adding_arc_never_hurts()
    test_scaling_scales_distances()
    test_removing_arc_never_helps()
    test_bridges_tiny()
    test_projection_collapses_parallel_and_loops()
    test_negative_weight_rejected()
    test_bridges_disconnected()
    print("all tests passed")