# solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84193CF0F5BE3657`
> Repository: project-sekai-ctf/sekaictf-2023
> Original path: ppc/mikusweeper/solution/solve.py
> Source: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/ppc/mikusweeper/solution/solve.py
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Sekaictf 2023
**Difficulty:** 

## Description

# Returns a list of tuples as a path from the given source to the given destination # Path status can be "c0","c1",...,"c8","key"

## Concept

# Returns a list of tuples as a path from the given source to the given destination # Path status can be "c0","c1",...,"c8","key"

## Objective

Use the documented solution script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solution
- miscellaneous

## Phases

### analysis: Review the documented script

# Returns a list of tuples as a path from the given source to the given destination # Path status can be "c0","c1",...,"c8","key"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solution

Run the documented solution script with challenge-specific values.

```python
from websocket import create_connection
import json

ws = create_connection("ws://mikusweeper.chals.sekai.team/socket")

def find_path(map, src: tuple, dest: tuple):
    # Returns a list of tuples as a path from the given source to the given destination
    # Path status can be "c0","c1",...,"c8","key"
    d = {
        src:{"min_dist": 0, "previous":None}
    }
    queue = [src]
    targets = set()

    while len(queue) > 0:
        i,j = queue.pop(0)
        previous = (i,j)
        shortest_distance = d[(i,j)]["min_dist"]

        for di, dj in [(0,-1), (-1,0), (0,1), (1,0)]:
            ni, nj = i+di, j+dj

            if ni = len(map) or nj >= len(map[0]):
                continue
            if map[ni][nj] == "bomb" or map[ni][nj] == "covered":
                continue

            if (ni, nj) not in d:
                d[(ni,nj)] = {"min_dist": shortest_distance+1, "previous": previous}
                queue.append((ni,nj))
            else:
                # if (ni,nj) is already inside d, check if the new "min_dist" is shorter than the orignal
                # update the original only if the new shorter distance is in fact shorter
                original_shortest_distance = d[(ni,nj)]["min_dist"]
                if shortest_distance + 1  int:
    # returns number of bombs around curr
    count = 0
    for i, j in [(0, 1), (1, 0), (0, -1), (-1, 0), (-1, -1), (-1, 1), (1, -1), (1, 1)]:
        x, y = curr[0] + i, curr[1] + j
        if 0  int:
    # returns number of covered around curr
    count = 0
    for i, j in [(0, 1), (1, 0), (0, -1), (-1, 0), (-1, -1), (-1, 1), (1, -1), (1, 1)]:
        x, y = curr[0] + i, curr[1] + j
        if 0  int:
    # returns number of covered or bombs around curr
    count = 0
    for i, j in [(0, 1), (1, 0), (0, -1), (-1, 0), (-1, -1), (-1, 1), (1, -1), (1, 1)]:
        x, y = curr[0] + i, curr[1] + j
        if 0  bool:
    # returns true if curr is a safe covered tile
    if map[curr[0]][curr[1]] != 'covered': return False
    for i, j in [(0, 1), (1, 0), (0, -1), (-1, 0), (-1, -1), (-1, 1), (1, -1), (1, 1)]:
        x, y = curr[0] + i, curr[1] + j
        if 0  path[q+1][0]: payload.append("up")
                        elif path[q][1]  0 and moved:
        moved = False
        safe_tiles.sort(key=lambda x: abs(x[0]-curr[0]) + abs(x[1]-curr[1]))
        for i in range(len(safe_tiles)):
            next = safe_tiles[i]
            # print(f"Moving to safe tile {next}")
            # temporarily mark next as c0
            map[next[0]][next[1]] = 'c0'
            path = find_path(map, curr, next)
            if path is not None:
                # print(f"Found a path to safe tile {next}, path: {path}")
                for q in range(len(path)-1):
                    if path[q][0]  path[q+1][0]: payload.append("up")
                    elif path[q][1]  0:
        print(payload)
        payload = "\n".join(payload)
        ws.send(payload)
    else:
        '''
        Step 3: Worst case where no safe tiles can be found, we need to guess.
        Find closest covered tile and move to it.
        '''
        print("No safe tiles found, guessing...")
        covered_tiles = []
        for i in range(len(map)):
            for j in range(len(map[0])):
                if map[i][j] == 'covered':
                    covered_tiles.append((i, j))
        covered_tiles.sort(key=lambda x: abs(x[0]-hero[0]) + abs(x[1]-hero[1]))
        curr = 0
        try:
            while True:
                next = covered_tiles[curr]
                map[next[0]][next[1]] = 'c0'
                path = find_path(map, hero, next)
                if path is not None:
                    print(f"Found a path to guess tile {next}, path: {path}")
                    payload = []
                    for q in range(len(path)-1):
                        if path[q][0]  path[q+1][0]: payload.append("up")
                        elif path[q][1] < path[q+1][1]: payload.append("right")
                        else: payload.append("left")
                    payload = "\n".join(payload)
                    ws.send(payload)
                    break
                else:
                    # print(f"No path to guess tile {next}")
                    map[next[0]][next[1]] = 'covered'
                    curr += 1
        except:
            '''
            Interesting part: It can happen if we guessed a wrong tile and go into a "mine circle", hence we cannot exit.
            In theory we can process this part by losing 1 life to get out of the circle, but it's not implemented here.
            My script gets flag every 3 or 4 runs in 60 seconds, so I don't care about this part. Rerun script!
            '''
            print_debug(map, hero, 20)
            exit(0)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `project-sekai-ctf/sekaictf-2023`
- Path: `ppc/mikusweeper/solution/solve.py`
- Commit: `4dc0f1fb2836c64b3a502e2538ba32530996b8c9`
- URL: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/ppc/mikusweeper/solution/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
