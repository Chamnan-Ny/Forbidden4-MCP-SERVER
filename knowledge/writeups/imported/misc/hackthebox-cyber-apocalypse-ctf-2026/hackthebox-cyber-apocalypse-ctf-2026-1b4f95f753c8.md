# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5C23D71179EDE1E1`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: coding/Rumor Spine/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/coding/Rumor%20Spine/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Rumour Spine ​ 9th July 2026 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Hard

## Concept

Rumour Spine ​ 9th July 2026 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Hard

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Graph modelling, including transforming one graph problem into another
- Max-flow / min-cut theory (Menger's theorem)
- Implementing an efficient flow algorithm (Dinic's)

## Tools

python

## Phases

### analysis: Step 2: Split every node into an "in" half and an "out" half

Replace each node v with two nodes, v_in and v_out, joined by an internal edge. This internal edge is where a node's "capacity" of 1 (it can only be exposed once) actually lives: For every node except S and T, cap is 1 — using that hand in a path consumes its one unit of capacity. For S and T themselves, cap is effectively infinite, since the coordinator and the target district are never candidates for exposure.

```python
d.add_edge(2*v, 2*v + 1, cap)
```

### analysis: Step 3: Rewire the original edges through the split nodes

An original directed link u -> v becomes an edge from u's out-half to v's in-half, with unlimited capacity — the graph's links were never the scarce resource, only the hands are.

```python
d.add_edge(2*u + 1, 2*v, INF)
```

### analysis: Step 5: Dinic's algorithm — level graph

Dinic's algorithm alternates two phases. The first builds a level graph with BFS from the source, recording each reachable node's distance: If t is unreachable, no more augmenting flow exists and the algorithm stops.

```python
def bfs(self, s, t, level):
    level[:] = [-1]*len(self.g); level[s] = 0
    q = deque([s])
    while q:
        u = q.popleft()
        for i in self.g[u]:
            v, cap = self.edges[i]
            if cap > 0 and level[v] = 0
```

### analysis: Step 6: Dinic's algorithm — blocking flow

The second phase pushes flow only along edges that strictly increase the BFS level (level[v] == level[u] + 1), using DFS with an iterator per node so each edge is only ever reconsidered, never rescanned from scratch: Repeating BFS + blocking-flow phases until BFS can no longer reach t accumulates the total max flow, which is the answer.

```python
def dfs(self, u, t, f, level, it):
    if u == t: return f
    while it[u]  0 and level[v] == level[u]+1:
            d = self.dfs(v, t, min(f, cap), level, it)
            if d > 0:
                self.edges[i][1] -= d; self.edges[i^1][1] += d
                return d
        it[u] += 1
    return 0
```

### analysis: Worked example

The four coordinator→target paths in the sample graph are: No single hand appears on all four paths, so exposing any one hand still leaves at least one route open — a min cut of 1 is impossible. Exposing both hand 1 and hand 2 breaks every path, since every route out of the coordinator must pass through one of them first. After node splitting, this shows up as a max flow of exactly 2 units from 0_out to 6_in, each unit forced through either hand 1's or hand 2's internal capacity-1 edge.

Documented artifact:
0 -> 1 -> 3 -> 6
0 -> 1 -> 4 -> 6
0 -> 2 -> 3 -> 6
0 -> 2 -> 4 -> 6

**Expected:** shows up as a max flow of exactly 2 units from 0_out to 6_in, each unit forced through either hand 1's or hand 2's internal capacity-1 edge.

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `coding/Rumor Spine/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/coding/Rumor%20Spine/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
