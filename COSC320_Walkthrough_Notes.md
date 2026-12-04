# COSC 320 walkthrough notes

Record a single narrated screen video of no more than 20 minutes. Each member speaks about work they actually performed and can explain. Use these notes to rehearse.

| Time | On screen | Talking points |
| --- | --- | --- |
| 0:00–2:00 | Repository and CSVs | Show the study boundary, source IDs, and the difference between 50 physical links and 100 directed arcs. |
| 2:00–10:00 | Team's algorithm code | Have each algorithm contributor explain their own functions. Show BFS, DFS, priority-queue Dijkstra, and the low-link bridge and articulation logic. |
| 10:00–16:00 | Running app | Launch `python src/app.py`. Show Camden Yards → BWI Airport at 27 minutes. Find V27 → V26, add 5 minutes to its displayed weight, and confirm 32 minutes. Reset, remove V27, and check the airport route again. If the selected endpoints change after station removal, select Camden Yards and BWI Airport before recomputing. |
| 16:00–20:00 | Verification and contributions | Run `python tests/test_algorithms.py`, explain one result, and show files or commits for each member's own work. |

## Practice narration for the app demo

“I’m showing how the interface uses the same graph as the command-line scripts. I’ll start with Camden Yards as the origin and BWI Airport as the destination. Dijkstra gives a modeled travel time of 27 minutes. Next I’ll add five minutes to the airport-bound connection from BWI Business District. When I recompute, I expect 32 minutes. I’ll reset the graph, remove BWI Business District, and check the route again. In this dataset, that station is the airport’s only connection to the rest of the network.”

Describe only the work you actually did. If you tested the app, say what you tested and what you observed. The interface was AI-assisted and is documented in AI_USAGE.md. To satisfy the individual code requirement, show a file or function you personally worked on and explain one choice or edge case.

## Recording on Windows

Open the app and source files first. Use PowerPoint's screen recording or another recorder that captures your microphone and screen. Make a short test recording to verify the audio and check that menus and output are readable. Record the team walkthrough, export or save it as MP4, then play it back before putting it into the submission ZIP.
