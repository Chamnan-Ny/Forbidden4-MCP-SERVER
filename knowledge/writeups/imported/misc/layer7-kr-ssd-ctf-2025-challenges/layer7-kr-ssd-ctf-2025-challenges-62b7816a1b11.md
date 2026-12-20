# 술식전개

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7DCF40AA0D37E09`
> Repository: layer7-kr/SSD-CTF-2025-Challenges
> Original path: Programming/술식전개/writeup.md
> Source: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/Programming/술식전개/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SSD CTF 2025 Challenges
**Difficulty:** 

## Description

Visited배열에 방문 여부와 최단거리를 저장합니다. 아카자가 이동할 때는 F만큼 떨어져있으며 무한성의 범위를 벗어나지 않는 방들에 대해 차례대로 방문을 하는 것으로 너비우선탐색을 진행합니다. 이때 F ≤ 900 이고, 시간복잡도는 O(F * N * M)으로, 모든 방을 방문하더라도 시간 제한을 통과합니다.

## Concept

Visited배열에 방문 여부와 최단거리를 저장합니다. 아카자가 이동할 때는 F만큼 떨어져있으며 무한성의 범위를 벗어나지 않는 방들에 대해 차례대로 방문을 하는 것으로 너비우선탐색을 진행합니다. 이때 F ≤ 900 이고, 시간복잡도는 O(F * N * M)으로, 모든 방을 방문하더라도 시간 제한을 통과합니다.

## Objective

Reproduce the documented solution for 술식전개 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import sys
from collections import deque
input = sys.stdin.readline

N, M = map(int, input().split())
a, b, c, d = map(int, input().split())
Map = [list(map(int, input().split())) for _ in range(N)]
Visited = [[-1]*M for _ in range(N)]

def sum_domain(y, x):
    total = 0
    for i in range(y - 1, y + 2):
        for j in range(x - 1, x + 2):
            if 0 <= i < N and 0 <= j < M:
                total += Map[i][j]
    return total

def bfs(start):
    nodes = deque()
    nodes.append(start)
    Visited[start[0]][start[1]] = 0 

    while nodes:
        cy, cx = nodes.popleft()

        if (cy, cx) == (a, b):
            return Visited[cy][cx]

        F = sum_domain(cy, cx)

        for dy in range(-F, F + 1):
            dx = F - abs(dy)
            ny = cy + dy
            for nx in [cx + dx, cx - dx]:
                if 0 <= ny < N and 0 <= nx < M:
                    if Visited[ny][nx] == -1:
                        Visited[ny][nx] = Visited[cy][cx] + 1
                        nodes.append((ny, nx))
    return ";("

print(bfs((c, d)))
```

## Source

- Repository: `layer7-kr/SSD-CTF-2025-Challenges`
- Path: `Programming/술식전개/writeup.md`
- Commit: `3efa3324bccffbbee1931429cf17e8f29063f47c`
- URL: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/Programming/술식전개/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
