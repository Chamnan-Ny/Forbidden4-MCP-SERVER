# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FA0D485A678CB989`
> Repository: hackthebox/business-ctf-2025
> Original path: coding/Honeypot/htb/solver.py
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/coding/Honeypot/htb/solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

!/usr/bin/env python3 # adjencency list instead of Node class - faster

## Concept

!/usr/bin/env python3 # adjencency list instead of Node class - faster

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- miscellaneous
- Node.js
- Python

## Tools

python

## Phases

### analysis: Review the documented script

!/usr/bin/env python3 # adjencency list instead of Node class - faster

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
#!/usr/bin/env python3
from collections import defaultdict, deque

def solve():
  n = int(input())
  # adjencency list instead of Node class - faster
  tree = defaultdict(list)
  for _ in range(n-1):
    p, c = map(int, input().split(" - "))
    tree[p].append(c)
    tree[c].append(p)
  honeypot = int(input().strip())

  parent = [0] * (n + 1)
  contains_honeypot = [False] * (n + 1)
  subtree_size = [0] * (n + 1)

  post_order = []
  stack = deque([1])
  while stack:
    node = stack.pop()
    post_order.append(node)
    for neighbor in tree[node]:
      if neighbor == parent[node]: continue
      parent[neighbor] = node
      stack.append(neighbor)

  for node in reversed(post_order):
    subtree_size[node] = 1
    contains_honeypot[node] = node == honeypot
    for neighbor in tree[node]:
      if neighbor == parent[node]: continue
      subtree_size[node] += subtree_size[neighbor]
      contains_honeypot[node] |= contains_honeypot[neighbor]
  
  biggest_subtree, firewall_node = 0, 0
  for node in range(1, n + 1):
    if subtree_size[node] > biggest_subtree and not contains_honeypot[node]:
      biggest_subtree = subtree_size[node]
      firewall_node = node
  
  print(n - biggest_subtree)

solve()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `coding/Honeypot/htb/solver.py`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/coding/Honeypot/htb/solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
