from algorithms import find_bridges_and_articulation

tiny = {
    "A": ["B"],
    "B": ["A", "C", "D"],
    "C": ["B", "D"],
    "D": ["B", "C", "E"],
    "E": ["D"],
}
print(find_bridges_and_articulation(tiny))
print("expected: ([('A', 'B'), ('D', 'E')], ['B', 'D'])")