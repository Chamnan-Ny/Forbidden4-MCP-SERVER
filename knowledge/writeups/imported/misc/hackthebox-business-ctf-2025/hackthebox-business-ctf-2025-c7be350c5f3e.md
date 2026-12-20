# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4F4381B631AB6D06`
> Repository: hackthebox/business-ctf-2025
> Original path: coding/GhostPath/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/coding/GhostPath/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Ghost Path ​ 30th April 2025 / Document No. DYY.102.XX ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Hard ​ Classification: Official

## Concept

Ghost Path ​ 30th April 2025 / Document No. DYY.102.XX ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Hard ​ Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solid understanding of 2D grids and connected component labeling
- Familiarity with BFS (Breadth-First Search)
- Basic graph construction and traversal
- Understanding of tree depth, parent-child relationships
- Knowledge of binary lifting for fast LCA queries

## Tools

python

## Phases

### analysis: Solving the challenge

Input parsing and preparation is the first step in any coding challenge. N x M grid of cells is read, where each cell is either safe or a drone zone Q queries follow, each specifying two points on the grid (start and end) All coordinates are 1-indexed and are later converted to 0-indexed Next, we will be using a helper function to organize the query data: The helper function itself: Next up, we will perform BFS tagging to organize connected cells into regions with a given ID. Since this is not a

```python
data = sys.stdin
N, M = map(int, data.readline().split())
_map = [list(data.readline().strip()) for _ in range(N)]
Q = int(data.readline().strip())
coords = [data.readline().strip() for _ in range(Q)]
```

**Expected:** returns 2 variables: 1.

### analysis: Solving the challenge (command 2)

Input parsing and preparation is the first step in any coding challenge. N x M grid of cells is read, where each cell is either safe or a drone zone Q queries follow, each specifying two points on the grid (start and end) All coordinates are 1-indexed and are later converted to 0-indexed Next, we will be using a helper function to organize the query data: The helper function itself: Next up, we will perform BFS tagging to organize connected cells into regions with a given ID. Since this is not a

```python
start_end_coords = get_start_end_coords(coords)
```

**Expected:** returns 2 variables: 1.

### analysis: Solving the challenge (command 3)

Input parsing and preparation is the first step in any coding challenge. N x M grid of cells is read, where each cell is either safe or a drone zone Q queries follow, each specifying two points on the grid (start and end) All coordinates are 1-indexed and are later converted to 0-indexed Next, we will be using a helper function to organize the query data: The helper function itself: Next up, we will perform BFS tagging to organize connected cells into regions with a given ID. Since this is not a

```python
def get_start_end_coords(data):
  coords = []
  for d in data:
    x1, y1, x2, y2 = map(int, d.split())
    coords.append(((x1 - 1, y1 - 1), (x2 - 1, y2 - 1)))
  return coords
```

**Expected:** returns 2 variables: 1.

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `coding/GhostPath/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/coding/GhostPath/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
