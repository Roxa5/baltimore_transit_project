import csv

def load_graph(vertices_path, edges_path):
    name_to_id = {}
    with open(vertices_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            name_to_id[row["name"]] = row["vertex_id"]

    adj = {vid: [] for vid in name_to_id.values()}
    with open(edges_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            u = name_to_id[row["from_station"]]
            v = name_to_id[row["to_station"]]
            w = float(row["minutes"])
            adj[u].append((v, w, row["mode"]))
    return adj