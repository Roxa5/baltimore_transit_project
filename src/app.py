"""Run from the repository root with python src/app.py (requires Tkinter)."""

import csv
import math
import tkinter as tk
from pathlib import Path
from tkinter import ttk

from algorithms import (
    bfs, dfs, dijkstra, dijkstra_limited, find_bridges_and_articulation,
    get_path, get_path_limited, undirected_projection,
)
from graph_io import load_graph

DATA = Path(__file__).resolve().parents[1] / "data"
COLORS = {"light_rail": "#1667a5", "metro": "#21754a", "walk": "#8156a6"}
METHODS = ("Dijkstra", "Transfer-limited Dijkstra", "BFS", "DFS")


def route(graph, start, goal, method, limit):
    if method == "Transfer-limited Dijkstra":
        costs, parents = dijkstra_limited(graph, start, limit)
        cost = min((value for (station, _), value in costs.items() if station == goal),
                   default=math.inf)
        return get_path_limited(parents, costs, start, goal), cost, []
    if method == "Dijkstra":
        costs, parents = dijkstra(graph, start)
        return get_path(parents, start, goal), costs[goal], []
    order, parents = (bfs if method == "BFS" else dfs)(graph, start)
    path = get_path(parents, start, goal)
    if path is None:
        return None, math.inf, order
    cost = sum(min(w for v, w, _ in graph[a] if v == b) for a, b in zip(path, path[1:]))
    return path, cost, order


class TransitApp:
    def __init__(self, root):
        root.title("Baltimore Transit Explorer")
        root.geometry("1140x760")
        with (DATA / "vertices.csv").open(newline="", encoding="utf-8") as file:
            self.stations = {row["vertex_id"]: row for row in csv.DictReader(file)}
        self.original = load_graph(DATA / "vertices.csv", DATA / "edges.csv")
        self.graph = {station: arcs.copy() for station, arcs in self.original.items()}
        panel = ttk.Frame(root, padding=12)
        panel.pack(side="left", fill="y")
        display = ttk.Frame(root, padding=12)
        display.pack(side="left", fill="both", expand=True)
        self.start = self.combo(panel, "Origin")
        self.goal = self.combo(panel, "Destination")
        self.method = self.combo(panel, "Algorithm", METHODS)
        self.method.current(0)
        self.limit = self.entry(panel, "Maximum walking transfers (0–48)", "1")
        ttk.Button(panel, text="Recompute route", command=self.refresh).pack(pady=6)
        self.arc = self.combo(panel, "Directed connection (mode, minutes)")
        self.weight = self.entry(panel, "New travel time in minutes", "")
        ttk.Button(panel, text="Update connection weight", command=self.edit_weight).pack(pady=3)
        ttk.Button(panel, text="Remove selected connection", command=self.remove_arc).pack(pady=3)
        self.station = self.combo(panel, "Station to remove")
        ttk.Button(panel, text="Remove selected station", command=self.remove_station).pack(pady=3)
        ttk.Button(panel, text="Reset network", command=self.reset).pack(pady=6)
        self.status = ttk.Label(panel, wraplength=295)
        self.status.pack(fill="x")
        ttk.Label(display, text="Blue: Light Rail   Green: Metro   Purple: Walk   Orange: Route").pack(anchor="w")
        ttk.Label(display, text="Dashed links: bridges   Red rings: articulation stations   Labels: minutes").pack(anchor="w")
        self.canvas = tk.Canvas(display, background="#f4f7fa", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.output = tk.Text(display, height=9, wrap="word", state="disabled")
        self.output.pack(fill="x")
        self.reset()
        self.canvas.bind("<Configure>", lambda event: self.draw())

    def combo(self, panel, label, values=()):
        ttk.Label(panel, text=label).pack(anchor="w", pady=(7, 0))
        box = ttk.Combobox(panel, width=42, state="readonly", values=values)
        box.pack(fill="x")
        return box

    def entry(self, panel, label, initial):
        ttk.Label(panel, text=label).pack(anchor="w", pady=(7, 0))
        field = ttk.Entry(panel)
        field.insert(0, initial)
        field.pack(fill="x")
        return field

    def reset(self):
        self.graph = {station: arcs.copy() for station, arcs in self.original.items()}
        self.sync()
        self.start.set(self.label("V01"))
        self.goal.set(self.label("V26"))
        self.refresh()

    def label(self, station):
        return f"{station}  {self.stations[station]['name']}"

    def sync(self):
        labels = [self.label(station) for station in sorted(self.graph)]
        for box in (self.start, self.goal, self.station):
            selected = box.get()
            box.configure(values=labels)
            box.set(selected if selected in labels else "")
        self.arcs = [(a, i) for a in sorted(self.graph) for i in range(len(self.graph[a]))]
        names = []
        for a, i in self.arcs:
            b, weight, mode = self.graph[a][i]
            names.append(f"{a} → {b}  ({mode}, {weight:g} min)  [{i + 1}]")
        self.arc.configure(values=names)
        self.arc.set(names[0] if names else "")

    def edit_weight(self):
        try:
            value = float(self.weight.get())
            if not math.isfinite(value) or value < 0:
                raise ValueError
        except ValueError:
            self.status.configure(text="Enter a finite travel time of zero or more minutes.")
            return
        index = self.arc.current()
        if index >= 0:
            a, i = self.arcs[index]
            b, _, mode = self.graph[a][i]
            self.graph[a][i] = (b, value, mode)
            self.sync()
            self.arc.current(index)
            self.refresh()

    def remove_arc(self):
        index = self.arc.current()
        if index >= 0:
            a, i = self.arcs[index]
            del self.graph[a][i]
            self.sync()
            self.refresh()

    def remove_station(self):
        station = self.station.get().split("  ", 1)[0]
        if station in self.graph:
            del self.graph[station]
            for a, arcs in self.graph.items():
                self.graph[a] = [arc for arc in arcs if arc[0] != station]
            self.sync()
            self.refresh()

    def refresh(self):
        self.bridges, self.cuts = find_bridges_and_articulation(undirected_projection(self.graph))
        self.path = []
        self.status.configure(text=f"{len(self.graph)} stations, {len(self.bridges)} bridges, "
                                   f"{len(self.cuts)} articulation stations")
        message = "Choose an origin and destination."
        start, goal = [box.get().split("  ", 1)[0] for box in (self.start, self.goal)]
        if not self.graph:
            message = "No stations remain. Reset the network to continue."
        elif start in self.graph and goal in self.graph:
            method = self.method.get()
            try:
                limit = int(self.limit.get()) if method == METHODS[1] else 0
                if not 0 <= limit <= 48:
                    raise ValueError
            except ValueError:
                message = "Enter a whole-number walking limit from 0 to 48."
            else:
                path, cost, order = route(self.graph, start, goal, method, limit)
                self.path = path or []
                message = "No route found." if not path else (
                    f"{method} route  •  {cost:g} minutes\n" + " → ".join(map(self.label, path))
                )
                if order:
                    message += "\nVisit order: " + ", ".join(order)
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert("1.0", message)
        self.output.configure(state="disabled")
        self.draw()

    def draw(self):
        self.canvas.delete("all")
        if not self.graph:
            return
        coords = {s: (float(row["lon"]), float(row["lat"])) for s, row in self.stations.items()}
        west, east = min(x for x, _ in coords.values()), max(x for x, _ in coords.values())
        south, north = min(y for _, y in coords.values()), max(y for _, y in coords.values())
        width, height = self.canvas.winfo_width(), self.canvas.winfo_height()
        points = {s: (30 + (width - 60) * (x - west) / (east - west),
                      30 + (height - 60) * (north - y) / (north - south))
                  for s, (x, y) in coords.items()}
        bridges = set(self.bridges)
        path_arcs = set(zip(self.path, self.path[1:]))
        for a, arcs in self.graph.items():
            for b, weight, mode in arcs:
                x1, y1 = points[a]
                x2, y2 = points[b]
                length = math.hypot(x2 - x1, y2 - y1) or 1
                dx, dy = -3 * (y2 - y1) / length, 3 * (x2 - x1) / length
                on_path = (a, b) in path_arcs
                color = "#c15409" if on_path else COLORS.get(mode, "#425466")
                self.canvas.create_line(x1 + dx, y1 + dy, x2 + dx, y2 + dy,
                                        fill=color, width=3 if on_path else 1,
                                        dash=(4, 3) if tuple(sorted((a, b))) in bridges else (),
                                        arrow="last")
                self.canvas.create_text((x1 + x2) / 2 + 3 * dx, (y1 + y2) / 2 + 3 * dy,
                                        text=f"{weight:g}", fill=color, font=("TkDefaultFont", 8))
        for station in self.graph:
            x, y = points[station]
            self.canvas.create_oval(x - 4, y - 4, x + 4, y + 4, fill="white",
                                    outline="#b92937" if station in self.cuts else "#253443", width=2)


if __name__ == "__main__":
    root = tk.Tk()
    TransitApp(root)
    root.mainloop()
