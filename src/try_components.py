from algorithms import count_components

print(count_components({"A": ["B"], "B": ["A"], "C": []}), "expected 2")
print(count_components({"A": ["B"], "B": ["A", "C"], "C": ["B"]}), "expected 1")
print(count_components({}), "expected 0")