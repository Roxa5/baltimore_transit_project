# Baltimore Transit Network Analysis

This COSC 320 project uses a graph to model Baltimore-area Light Rail and Metro Subway stations. The graph has 48 stations, 50 physical connections, and 100 directed connections. Rail travel times come from sampled weekday schedules. Walking transfer times are estimates, and all weights are in minutes.

## How to run the project

Open a terminal in the project folder and run these commands with Python 3.

| Command | What it shows |
| --- | --- |
| `python src/stats.py` | The number of stations and connections in the graph. |
| `python tests/test_algorithms.py` | The algorithm checks. A successful run prints `all tests passed`. |
| `python src/routes.py` | Example routes and travel times. Camden Yards to BWI Airport takes 27 minutes in the model. |
| `python src/try_limited.py` | How limiting walking connections can change the fastest route. |
| `python src/try_real_bridges.py` | Which links and stations would split the undirected network if removed. |

## Walking limit example

Run `python src/try_limited.py`. With only one walking connection allowed, the fastest route goes straight from A to C and takes 5 minutes. When two walking connections are allowed, the route goes from A through B to C and takes 2 minutes. The algorithm tracks both the current station and how many walking connections the route has used.

## Where to find things

- `data/vertices.csv` lists the stations.
- `data/edges.csv` lists the directed connections and travel times.
- `data/sources.csv` records where the data came from.
- `src/algorithms.py` contains the graph algorithms.
- `tests/test_algorithms.py` contains the algorithm checks.
- `docs/graph_model.md` explains how the graph was built.

The route totals use the dataset’s travel times and exclude waiting time.


## Interactive app

Run `python src/app.py` from the project folder. The app uses Tkinter. On Linux, install your distribution’s Tkinter package if it is missing.

Select an origin and destination and click **Recompute route**. Choose Dijkstra for the fastest route, BFS or DFS to show traversal order, or Transfer-limited Dijkstra to set a maximum number of walking connections. To model a disruption, select a directed connection to remove or edit, or select a station to remove. The app recalculates the route and structural highlights after each edit. Use **Reset network** to restore the original data.
