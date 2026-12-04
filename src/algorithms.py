from collections import deque

def bfs(adj, start):
    visited = set()
    order = []      # stations in the order you visit them
    parent = {}     # parent[x] = the station you came from to reach x
    queue = deque()

 
    queue.append(start)
    visited.add(start)

    while queue:
        current = queue.popleft()
        order.append(current)

        for neighbor, weight, mode in sorted(adj.get(current, [])):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)
    return order, parent

def dfs(adj, start):
    visited = set()
    order = []
    parent = {}
    stack = [(start, None)]   # each entry is (station, who sent us here)

    while stack:
        current, from_station = stack.pop()
        if current in visited:
            continue
        visited.add(current)
        order.append(current)
        parent[current] = from_station

        for neighbor, weight, mode in sorted(adj.get(current, []), reverse=True):
            if neighbor not in visited:
                stack.append((neighbor, current))

    return order, parent

import heapq

def dijkstra(adj, start):
    dist = {v: float("inf") for v in adj}
    parent = {}
    dist[start] = 0
    heap = [(0, start)]     # (total minutes so far, station)

    while heap:
        current_dist, current = heapq.heappop(heap)

        if current_dist > dist[current]:
            continue

        for neighbor, weight, mode in adj.get(current, []):
            if weight < 0:
                raise ValueError("Negative weight detected, Dijkstra's algorithm cannot handle this.")
            new_dist = current_dist + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                parent[neighbor] = current
                heapq.heappush(heap, (new_dist, neighbor))

    return dist, parent

def dijkstra_limited(adj, start, max_transfers):
    dist = {(start, 0): 0}
    parent = {}
    heap = [(0, start, 0)]     # (minutes so far, station, transfers used)

    while heap:
        current_dist, current, transfers = heapq.heappop(heap)

        if (current, transfers) in dist and current_dist > dist[(current, transfers)]:
            continue

        for neighbor, weight, mode in adj.get(current, []):
            if weight < 0:
                raise ValueError("Negative weight detected, Dijkstra's algorithm cannot handle this.")
            new_dist = current_dist + weight
            new_transfers = transfers + (1 if mode == 'walk' else 0)

            if new_transfers <= max_transfers:
                if (neighbor, new_transfers) not in dist or new_dist < dist[(neighbor, new_transfers)]:
                    dist[(neighbor, new_transfers)] = new_dist
                    parent[(neighbor, new_transfers)] = (current, transfers)
                    heapq.heappush(heap, (new_dist, neighbor, new_transfers))

    return dist, parent

def get_path_limited(parent, dist, start, goal):
    if goal == start:
        return [start]

    end_states = [s for s in dist if s[0] == goal]
    if not end_states:
        return None
    state = min(end_states, key=lambda s: dist[s])

    path = [goal]

    while state != (start, 0):
        state = parent[state]
        path.append(state[0])

    path.reverse()
    return path

def get_path(parent, start, goal):
    if start == goal:
        return [start]
    if goal not in parent:
        return []
    path = []
    current = goal
    while current != start:
        path.append(current)
        current = parent.get(current)
        if current is None:
            return []  
    path.append(start)
    path.reverse()
    return path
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


def undirected_projection(adj):
    undirected_adj = {}
    for u in adj:
        if u not in undirected_adj:
            undirected_adj[u] = set()
        for v, w, mode in adj[u]:
            if v not in undirected_adj:
                undirected_adj[v] = set()
            if v == u:
                continue
            undirected_adj[u].add(v)
            undirected_adj[v].add(u)
    for x in undirected_adj:
        undirected_adj[x] = sorted(undirected_adj[x])
    return undirected_adj

def find_bridges_and_articulation(proj):
    disc = {}
    low = {}
    bridges = []
    articulation = set()
    timer = [0]

    def visit(u, parent):
        disc[u] = low[u] = timer[0]
        timer[0] += 1
        children = 0

        for v in proj[u]:
            if v == parent:
                continue
            if v not in disc:
                children += 1
                visit(v, u)
                low[u] = min(low[u], low[v])
                if low[v] > disc[u]:
                    bridges.append(tuple(sorted((u, v))))
                if low[v] >= disc[u] and parent is not None:
                    articulation.add(u)
            else:
                low[u] = min(low[u], disc[v])

        if parent is None and children >= 2:
            articulation.add(u)

    for station in sorted(proj):
        if station not in disc:
            visit(station, None)

    return sorted(bridges), sorted(articulation)

def count_components(proj):
    seen = set()
    count = 0
    for station in sorted(proj):
        if station not in seen:
            count += 1
            stack = [station]
            while stack:
                current = stack.pop()
                if current not in seen:
                    seen.add(current)
                    for neighbor in proj.get(current, []):
                        if neighbor not in seen:
                            stack.append(neighbor)
    return count 

def without_link(proj, a, b):
    new = {}
    for u in proj:
        new[u] = []
        for x in proj[u]:
            if (u == a and x == b) or (u == b and x == a):
                continue
            new[u].append(x)
    return new

def without_station(proj, w):
    new = {}
    for u in proj:
        if u == w:
            continue
        new[u] = []
        for x in proj[u]:
            if x == w:
                continue
            new[u].append(x)
    return new