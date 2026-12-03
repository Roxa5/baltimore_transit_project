# Graph Model

## 1. Definition
The network is a directed weighted graph G = (V, E, w).

- **V** is the set of stations. Each vertex is one named station a Light Rail or Metro station with a unique ID (V01–V48), a mode, and a latitude/longitude taken from the
  GTFS stops file. |V| = 48.
- **E** is the set of directed arcs. An arc (u, v) means a traveler can go directly from
  station u to station v. |E| = 100.
- **w(u, v)** is the travel time in **minutes**. Rail weights are published scheduled
  times (differences between consecutive stop times on sampled weekday trips). Walking
  weights are estimates from Google Maps.

## 2. Arcs vs. physical connections
A physical connection is one real link between two stations. A link usable in both
directions is one physical connection but two arcs. There are 50 physical connections
(46 rail, 4 walking) and 100 arcs, so every connection has an arc in each direction.

## 3. Parallel services
[Explain what you did when several trips covered the same pair of stations. In my data,
trips on the same pattern had identical times, so I kept one row per directed pair. Each
pair has at most one arc, which the matrix check confirms: 100 arcs fill 100 cells.]

## 4. Missing edges and transfers
- No direct link between two stations means **no arc** in the adjacency list and
  **infinity** in the matrix.
- A transfer between modes is a walking arc with an estimated time. [State what the
  4 transfers are.]
- Waiting time is not in the base weights. [Say where it is handled, e.g. the
  waiting-time scenarios.]

## 5. Why the graph is directed
Northbound and southbound platforms are merged into one station, but scheduled travel
times can differ by direction. 16 of the 50 physical connections have different
published times in each direction, so one undirected weight would lose information.

## 6. Size, density, and storage
- Directed density = |E| / (|V|(|V|−1)) = 100 / (48 · 47) ≈ 0.0443.
- Undirected density = 50 / (48 · 47 / 2) ≈ 0.0443.
- The adjacency matrix has 48 × 48 = 2,304 cells, and only 100 hold an arc.
- The adjacency list stores 48 lists with 100 total entries (neighbor, minutes, mode).
- At about 4% density the graph is sparse, so the list is the better representation.
  [Justify in your own words, and say the matrix is still generated for the report.]

## 7. Connectivity
Weak connectivity: [fill in after BFS on the undirected view. Report the number of
components.]