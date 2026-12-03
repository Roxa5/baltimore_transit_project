from algorithms import without_link, without_station, count_components

tiny = {"A": ["B"], "B": ["A", "C"], "C": ["B"]}
print(without_link(tiny, "A", "B"))
print("expected: {'A': [], 'B': ['C'], 'C': ['B']}")
print(tiny)
print("expected: {'A': ['B'], 'B': ['A', 'C'], 'C': ['B']}")

print(without_station(tiny, "B"))
print("expected: {'A': [], 'C': []}")
print(without_station(tiny, "A"))
print("expected: {'B': ['C'], 'C': ['B']}")
print(tiny)
print("expected original unchanged: {'A': ['B'], 'B': ['A', 'C'], 'C': ['B']}")
print(count_components(without_station(tiny, "B")), "expected 2")
print(count_components(without_station(tiny, "A")), "expected 1")