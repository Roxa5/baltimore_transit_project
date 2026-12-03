import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))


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
# NEW TESTS GO ABOVE THIS LINE


if __name__ == "__main__":
    test_cheaper_detour()
    test_unreachable_station()
    test_zero_weight_arc()
    print("all tests passed")