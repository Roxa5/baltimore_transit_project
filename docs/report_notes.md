tiny dist: {'A': 0, 'B': 3, 'C': 1, 'D': 4, 'E': inf}
expected: A=0, B=3, C=1, D=4, E=inf
tiny parent: {'B': 'C', 'C': 'A', 'D': 'B'}
expected: C from A, B from C, D from B
negative weight: caught, good
reachable: 48 of 48
longest trip from V01 (minutes): 54.0

reachable 48 of 48, longest trip from V01 54 minutes

V01 to V26 runs Camden Station down the line through Linthicum to BWI Airport, 27 minutes. I added up the minutes for those ten hops from edges (2+2+2+2+2+3+2+4+5+3) and got 27, the code agrees

# output try_real_bridges.py

pieces in the network: 1
bridges found: 42
   Camden Station / Camden Yards -- Convention Center
   Camden Station / Camden Yards -- Hamburg Street
   Convention Center -- Baltimore Arena (University Center)
   Mt. Vernon (Centre Street) -- Cultural Center / State Center
   Cultural Center / State Center -- Mt. Royal / MICA
   Mt. Royal / MICA -- North Avenue
   Mt. Royal / MICA -- Penn Station
   Glen Burnie (Cromwell) -- Ferndale
   Ferndale -- Linthicum
   Linthicum -- North Linthicum
   Linthicum -- BWI Business District
   North Linthicum -- Nursery Road
   Nursery Road -- Baltimore Highlands
   Baltimore Highlands -- Patapsco
   Patapsco -- Cherry Hill
   Cherry Hill -- Westport
   Westport -- Hamburg Street
   North Avenue -- MTA Light Rail Division
   MTA Light Rail Division -- Woodberry
   Woodberry -- Cold Spring Lane
   Cold Spring Lane -- Mt. Washington
   Mt. Washington -- Falls Road
   Falls Road -- Lutherville
   Lutherville -- Timonium
   Timonium -- Fairgrounds
   BWI Airport -- BWI Business District
   Fairgrounds -- Warren Road
   Warren Road -- Gilroy Road
   Gilroy Road -- McCormick Road
   McCormick Road -- Pepper Road
   Pepper Road -- Hunt Valley
   OWINGS MILLS STATION (METRO) -- OLD COURT STATION (METRO)   OLD COURT STATION (METRO) -- MILFORD MILL STATION (METRO)   MILFORD MILL STATION (METRO) -- REISTERSTOWN PLAZA STATION (METRO)
   REISTERSTOWN PLAZA STATION (METRO) -- ROGERS AVE STATION (METRO)
   ROGERS AVE STATION (METRO) -- WEST COLD SPRING STATION (METRO)
   WEST COLD SPRING STATION (METRO) -- MONDAWMIN STATION (METRO)
   MONDAWMIN STATION (METRO) -- PENN NORTH STATION (METRO)
   PENN NORTH STATION (METRO) -- UPTON STATION (METRO)
   UPTON STATION (METRO) -- STATE CENTER (METRO)
   CHARLES CENTER (METRO) -- SHOT TOWER STATION (METRO)
   SHOT TOWER STATION (METRO) -- JOHNS HOPKINS STATION (METRO)
articulation points found: 40
   Camden Station / Camden Yards
   Convention Center
   Baltimore Arena (University Center)
   Mt. Vernon (Centre Street)
   Cultural Center / State Center
   Mt. Royal / MICA
   Ferndale
   Linthicum
   North Linthicum
   Nursery Road
   Baltimore Highlands
   Patapsco
   Cherry Hill
   Westport
   Hamburg Street
   North Avenue
   MTA Light Rail Division
   Woodberry
   Cold Spring Lane
   Mt. Washington
   Falls Road
   Lutherville
   Timonium
   BWI Business District
   Fairgrounds
   Warren Road
   Gilroy Road
   McCormick Road
   Pepper Road
   OLD COURT STATION (METRO)
   MILFORD MILL STATION (METRO)
   REISTERSTOWN PLAZA STATION (METRO)
   ROGERS AVE STATION (METRO)
   WEST COLD SPRING STATION (METRO)
   MONDAWMIN STATION (METRO)
   PENN NORTH STATION (METRO)
   UPTON STATION (METRO)
   STATE CENTER (METRO)
   CHARLES CENTER (METRO)
   SHOT TOWER STATION (METRO)
links where the two methods disagree: 0 (want 0)
stations where the two methods disagree: 0 (want 0)

Question 1 (stays on one line): Camden Station to BWI Airport. 27 minutes, and you've hand-checked the total.

Question 2 (forced mode switch): Hunt Valley  to Johns Hopkins Station, and confirm in routes.py that it's a real route. It also sets up the next step, since a trip with a mode change is what the transfer limit applies to.

Question 3 (fewest stops differs from fastest): Camden Station to Owings Mills, with the 13-hop and 14-hop routes.