# DEFCON oCTF 2016 - PuzzleTime

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-56809311E4866E6B`
> Repository: ctfs/write-ups-2016
> Original path: open-ctf-2016/programming/puzzletime-200/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/open-ctf-2016/programming/puzzletime-200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Open CTF 2016
**Difficulty:** 

## Description

We are given a CSV file: We can see there are some "values" which are connected by edges. Moreover, it seems that this values lay in squares. First, we should get rid of Edge Ids and have ony values connected with values by a direction: Now we can assign coordinates to each square. The values are 3 bytes and probably correspond to RGB. Therefore after assigning coordinates to squares, we can draw an image. The image: The flag: PuzzleGoatKeyIsBestKey

## Concept

We are given a CSV file: We can see there are some "values" which are connected by edges. Moreover, it seems that this values lay in squares. First, we should get rid of Edge Ids and have ony values connected with values by a direction: Now we can assign coordinates to each square. The values are 3 bytes and probably correspond to RGB. Therefore after assigning coordinates to squares, we can draw an image. The image: The flag: PuzzleGoatKeyIsBestKey

## Objective

Reproduce the documented solution for DEFCON oCTF 2016 - PuzzleTime and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, file

## Phases

### analysis: Write-up

We are given a CSV file: We can see there are some "values" which are connected by edges. Moreover, it seems that this values lay in squares. First, we should get rid of Edge Ids and have ony values connected with values by a direction: Now we can assign coordinates to each square. The values are 3 bytes and probably correspond to RGB. Therefore after assigning coordinates to squares, we can draw an image. The image: The flag: PuzzleGoatKeyIsBestKey

```python
from collections import defaultdict

by_edge_id = {}
dirs = [(1, 0),(0, 1),(-1, 0),(0, -1)]
inv_dir = lambda x: (-x[0], -x[1])

edges = defaultdict(dict)

index2val = {}
m = {}
for i, line in enumerate(sorted(open("puzzle.txt"))):
    line = line.strip()
    if not line or "Id" in line:
        continue
    v, r, d, l, u = line.strip().split(",")
    v = int(v[2:], 16)
    index2val[i] = v
    r, d, l, u = map(int, [r, d, l, u])
    for dir, eid in zip(dirs, [r, d, l, u]):
        if eid not in by_edge_id:
            by_edge_id[eid] = (dir, i)
        else:
            dir, i0 = by_edge_id[eid]
            edges[i0][dir] = i
            edges[i][inv_dir(dir)] = i0
```

**Expected:** Value,Right Edge Id,Bottom Edge Id,Left Edge Id,Top Edge Id
0x111811,105686801264,887560873655,312990448974,548925778434
...

### analysis: Write-up (command 2)

We are given a CSV file: We can see there are some "values" which are connected by edges. Moreover, it seems that this values lay in squares. First, we should get rid of Edge Ids and have ony values connected with values by a direction: Now we can assign coordinates to each square. The values are 3 bytes and probably correspond to RGB. Therefore after assigning coordinates to squares, we can draw an image. The image: The flag: PuzzleGoatKeyIsBestKey

```python
xmin, ymin = 999999999, 999999999
xmax, ymax = -99999999, -99999999

mp = {}
visited = set()
stack = []
stack.append((0, 0, 0))
while stack:
    i, x, y = stack.pop()
    xmin = min(x, xmin)
    ymin = min(y, ymin)
    xmax = max(x, xmax)
    ymax = max(y, ymax)

    visited.add(i)
    mp[y,x] = i
    for dir, i2 in edges[i].items():
        if i2 not in visited:
            stack.append( (i2, x+dir[0], y+dir[1]) )

from struct import pack
from PIL import Image

im = Image.new("RGB", (xmax - xmin + 1, ymax - ymin + 1), "green")
for y, x in mp:
    i = mp[y,x]
    val = index2val[i]
    color = map(ord, pack("<I", val)[:3])
    im.putpixel((x - xmin, y - ymin), tuple(color))

im.save("out.png")
```

**Expected:** Value,Right Edge Id,Bottom Edge Id,Left Edge Id,Top Edge Id
0x111811,105686801264,887560873655,312990448974,548925778434
...

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `open-ctf-2016/programming/puzzletime-200/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/open-ctf-2016/programming/puzzletime-200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
