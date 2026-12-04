# Baltimore Transportation Network Analysis

COSC 320 · Fall 2026 · Morgan State University  
Team and authors: [Enter names]  
Repository: [Enter instructor-assigned repository]  
Evidence snapshot: 16a7b39

## 1. Scope and data (about one page)

The team modeled 48 Baltimore-area Light Rail and Metro Subway stations. Walking links connect selected stations across modes. The network contains 50 physical connections represented by 100 directed arcs. This is a sampled rail network with walking transfers. It does not represent bus service, every departure, or live operating conditions.

The Light Rail and Metro records come from MDOT MTA static GTFS feeds retrieved November 26, 2026. The documented method derives rail weights from consecutive stop times on sampled weekday trips. Walking weights come from Google Maps directions retrieved November 27. These are walking estimates. The source IDs are stored in the CSV files. Rail times are published schedule values, and the base weights exclude waiting time.

**Team to complete:** Describe the geographic boundary, exact criteria for selecting trips and transfers, treatment of duplicate or conflicting observations, and how team members checked representative GTFS records. Give row-level examples using actual station IDs, trip IDs, source IDs, and time differences.

## 2. Graph representation (about one page)

Each vertex represents a station. An arc represents movement from one station to another. Its weight is travel time in minutes, and its mode identifies rail or walking. The loader builds an adjacency list from the canonical CSVs. The matrix summary uses infinity for a missing arc and takes the minimum weight when several arcs share an ordered pair.

The matrix has 2,304 cells and only 100 contain arcs. Directed density is 100 / (48 × 47), about 0.0443. Sixteen pairs have different weights in opposite directions. The undirected projection has one weak component. The adjacency list stores 48 station lists and 100 arc records, while the matrix uses space proportional to the square of the vertex count.

**Team to complete:** Explain how the source rows were collapsed into station-level links and how a walking arc counts toward the transfer limit.

## 3. Algorithms and mathematical justification (about two pages)

BFS and DFS show the station visit order. Dijkstra calculates travel-time routes. The constrained search tracks a state consisting of the station and the number of walking connections already used. The structural analysis uses a simple undirected projection. The projection collapses opposite directions and duplicate endpoint pairs.

**Team to complete:** Use your implementation to write the Dijkstra loop invariant, explain where nonnegative weights enter the correctness argument, and derive the low-link bridge and articulation tests. Include root and nonroot articulation cases. Draw a small graph you created, show the queue or heap states and final result, and provide a counterexample to an assumption your team can explain. State deterministic tie behavior and time and space complexity for the implementation.

## 4. Routing and validation (about one page)

| Question | Verified model result |
| --- | --- |
| How long is the one-line trip from Camden Yards to BWI Airport? | 27 minutes. The CSV total matches Dijkstra. |
| Does reversing the Ferndale–Penn Station trip change the modeled time? | 37 minutes toward Penn Station and 40 on the return. Both CSV totals match. |
| Can Hunt Valley reach Johns Hopkins with a walking transfer restriction? | No route at limit 0. At limits 1 and 2, the route uses one walking connection and costs 54 minutes, independently summed from the CSV. |
| Is the fewest-hop trip from Camden Yards to Owings Mills also the fastest? | [Run the comparison and record each route, hop count, and independently summed cost.] |

The existing test script passed. It includes a separate exhaustive shortest-path oracle, cut comparisons using deletion, and metamorphic tests. The real-network projection has 42 bridges and 40 articulation stations. The deletion comparison reported zero disagreements for links and stations. These findings describe the modeled topology. They do not estimate the probability of a real service outage.

**Team to complete:** Inventory the eight hand-checked cases and 25 seeded graphs with their exact test names, expectations, and outputs. Add full paths to an appendix or results file.

## 5. Resilience and uncertainty (about two pages)

Run each intervention on a fresh copy of the baseline graph. Record the number of weak components, reachable ordered pairs among remaining stations, pairs that become unreachable, and route-time changes for pairs that remain reachable. For a station removal, report the removed station separately and compare reachability only across surviving stations. Count each origin–destination direction individually and exclude origin equal to destination.

| Proposed intervention | What to measure |
| --- | --- |
| Close BWI Business District station | Camden Yards to BWI Airport and network-wide reachability. |
| Remove both directions of BWI Business District–BWI Airport | Whether the airport becomes isolated and how many ordered pairs are lost. |
| Remove one nonbridge link in both directions | Choose and justify a link from the projection, then check whether alternate paths preserve reachability. |
| Remove only the BWI Business District → airport arc | Compare the trip to the airport with the reverse trip. |
| Increase the airport-bound arc by five minutes | Compare the route cost with the 27-minute baseline and check whether the route changes. |

One existing spot check raised the airport-bound route to 32 minutes after adding five minutes. Removing BWI Business District made that airport route unreachable in the edited graph. The full network-wide measures in the table still need to be run and recorded.

The team’s `src/experiments.py` script compares 2,256 ordered station pairs against the baseline. Each timing scenario changes one factor at a time. The following results were reproduced from the repository.

| Scenario | Pairs with longer trips | Largest increase |
| --- | ---: | ---: |
| Walking times multiplied by 1.5 | 952 | 2.50 min |
| Rail times multiplied by 1.10 | 2,251 | 8.00 min |
| Four minutes added per walking transfer | 952 | 4.00 min |
| Camden–Convention Center delay of 5 minutes | 910 | 5.00 min |
| Camden–Convention Center delay of 10 minutes | 910 | 10.00 min |
| Camden–Convention Center delay of 20 minutes | 910 | 20.00 min |

The airport route remained at 27 minutes under all three Camden–Convention Center delays. The Camden–Owings Mills trip increased from 33 minutes to 38, 43, and 53 minutes. Under the separate scenario that reduced walking times by 20%, Camden–Owings Mills switched to a different route and took 32.4 minutes, down from 33.0. These are deterministic model comparisons.

**Team to complete:** Explain why each timing and disruption magnitude was chosen. Run and document the closure interventions above and distinguish conclusions that hold across scenarios from those that depend on an assumption. Keep the scenario definitions and execution commands alongside the results.

## 6. Reproduction and limitations (about half a page)

From the project root, run `python src/stats.py`, `python tests/test_algorithms.py`, `python src/routes.py`, `python src/constrained_routes.py`, `python src/try_real_bridges.py`, and `python src/experiments.py` (from the repository root). The draft submission package includes logs and a JSON manifest. Run `python src/app.py` on a computer with Tkinter and a desktop display.

The results depend on the selected routes, sampled schedules, transfer estimates, and study boundary. The baseline does not include waiting or service interruptions. A bridge in the projection describes a structural dependency in this dataset. It does not imply that the actual transit system has no other travel options.

## Sources to cite

- MDOT MTA Light Rail static GTFS, retrieved November 26, 2026.
- MDOT MTA Metro Subway static GTFS, retrieved November 26, 2026.
- Google Maps walking directions, retrieved November 27, 2026.
- Repository source log: `data/sources.csv`.
