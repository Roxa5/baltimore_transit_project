import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
minutes = {}
with open(ROOT / "data" / "edges.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        key = (row["from_station"], row["to_station"])
        minutes[key] = min(float(row["minutes"]), minutes.get(key, float("inf")))

stations = [
    "Ferndale", "Linthicum", "North Linthicum", "Nursery Road",
    "Baltimore Highlands", "Patapsco", "Cherry Hill", "Westport",
    "Hamburg Street", "Camden Station / Camden Yards", "Convention Center",
    "Baltimore Arena (University Center)", "Lexington Market",
    "Mt. Vernon (Centre Street)", "Cultural Center / State Center",
    "Mt. Royal / MICA", "Penn Station",
]

total = 0
for a, b in zip(stations, stations[1:]):
    forward, back = minutes[(a, b)], minutes[(b, a)]
    flag = "   <-- differs" if forward != back else ""
    print(f"{a} -> {b}: {forward}  | back: {back}{flag}")
    total += back - forward
print("total (back minus forward):", total)