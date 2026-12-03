import math

def brute_force_shortest(adj, start, goal):
    best = [math.inf]

    def explore(current, cost, seen):
        if current == goal:
            best[0] = min(best[0], cost)
            return

        for neighbor, weight, mode in adj[current]:
            if neighbor in seen:
                continue
            explore(neighbor, cost + weight, seen | {neighbor})

    explore(start, 0, {start})
    return best[0]