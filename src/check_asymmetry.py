import csv
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GTFS = ROOT / "raw_data" / "light_rail"


def to_minutes(t):
    h, m, s = (int(x) for x in t.split(":"))
    return h * 60 + m + s / 60


def station(name):
    return name.replace("(Northbound)", "").replace("(Southbound)", "").strip()


stop_to_station = {}
with open(GTFS / "stops.txt", newline="", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        stop_to_station[row["stop_id"]] = station(row["stop_name"])

trips = {}
with open(GTFS / "stop_times.txt", newline="", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        if row["arrival_time"]:
            trips.setdefault(row["trip_id"], []).append(
                (int(row["stop_sequence"]), row["stop_id"], row["arrival_time"]))

times = {}
for stops in trips.values():
    stops.sort()
    for (_, a, ta), (_, b, tb) in zip(stops, stops[1:]):
        key = (stop_to_station.get(a), stop_to_station.get(b))
        times.setdefault(key, []).append(to_minutes(tb) - to_minutes(ta))


def summarize(a, b):
    v = times.get((a, b), [])
    if not v:
        return "no data"
    return f"n={len(v)}  min={min(v):.1f}  median={statistics.median(v):.1f}  max={max(v):.1f}"


hops = [
    ("Ferndale", "Linthicum"),
    ("Linthicum", "North Linthicum"),
    ("Nursery Road", "Baltimore Highlands"),
    ("Westport", "Hamburg Street"),
    ("Mt. Royal / MICA", "Penn Station"),
]
for a, b in hops:
    print(a, "->", b, ":", summarize(a, b))
    print("    back:", summarize(b, a))