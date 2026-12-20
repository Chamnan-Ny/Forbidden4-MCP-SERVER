# Treasure Map

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-971178AD8AAC7D30`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: misc/treasure_map/solve/README.md
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/misc/treasure_map/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

Description: "My treasure? If you want it, you can have it! Search for it! I left everything I gathered together in one place!" No file was provided.

## Concept

Description: "My treasure? If you want it, you can have it! Search for it! I left everything I gathered together in one place!" No file was provided.

## Objective

Reproduce the documented solution for Treasure Map and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

file

## Phases

### analysis: Writeup

Exploring the treasure map game reveals that the goal is to reach the treasure in an optimal path, we have 3 attempts but the basic solve is: First attempt: explore all the map and build the associated graph Second attempt: find the theorical optimal path and use it to get to the treasure Since the map is $1000 \times 1000$ and the visibility is restricted to a small window, the first attempt must be spent "scanning" the grid: Boustrophedon Path (Snake Pattern): The script moves the player in a

```py
def compute_optimal(grid, start, end):
    sx, sy = start
    ex, ey = end
    INF = float('inf')
    dist = {}
    pq = []
    init_t = grid[sy][sx]
    heapq.heappush(pq, (0, sx, sy, init_t, init_t))
    dist[(sx, sy, init_t, init_t)] = 0
    dirs = [(0, -1), (0, 1), (-1, 0), (1, 0)]
    while pq:
        cost, x, y, prev_t, cur_t = heapq.heappop(pq)
        if dist.get((x, y, prev_t, cur_t), INF) < cost:
            continue
        if (x, y) == (ex, ey):
            return cost
        for dx, dy in dirs:
            nx, ny = x + dx, y + dy
            if not (0 <= nx < MAP_W and 0 <= ny < MAP_H):
                continue
            next_t = grid[ny][nx]
            mc = move_cost(prev_t, cur_t, next_t)
            new_cost = cost + mc
            nstate = (nx, ny, cur_t, next_t)
            if new_cost < dist.get(nstate, INF):
                dist[nstate] = new_cost
                heapq.heappush(pq, (new_cost, nx, ny, cur_t, next_t))
    return INF
```

**Expected:** TERRAIN COSTS
  From       To           Cost
  ────────── ────────── ──────
  Plain      Plain           1
  Plain      Swamp           4
  Plain      Rock            7
  Swamp      Plain           6
  Swamp      Swamp           2
  Swamp      Rock            3
  Rock       Plain           2
  Rock       Swamp           8
  Rock       Rock            1

SPECIAL TRANSITION COSTS
  Prev       Current    Next         Cost
  ────────── ────────── ────────── ──────
  Plain      Swamp      Rock           10
  Rock       Plain      Swamp           9
  Swamp      Rock       Plain          11
  Plain      Rock       Swamp          12
  Rock       Swamp      Plain          13
  Swamp      Plain      Rock            8

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `misc/treasure_map/solve/README.md`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/misc/treasure_map/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
