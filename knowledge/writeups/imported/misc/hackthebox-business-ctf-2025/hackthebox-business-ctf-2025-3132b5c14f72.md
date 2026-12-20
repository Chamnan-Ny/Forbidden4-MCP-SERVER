# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1D77433BFFE9B58A`
> Repository: hackthebox/business-ctf-2025
> Original path: coding/Honeypot/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/coding/Honeypot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Honeypot ​ 30th April 2025 / Document No. DYY.102.XX ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Easy ​ Classification: Official

## Concept

Honeypot ​ 30th April 2025 / Document No. DYY.102.XX ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Easy ​ Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic understanding of trees and graph traversal

## Tools

python

## Phases

### analysis: Solving the challenge

To start, we will parse our input data and keep track of the network tree using adjacency lists for better performance. Next, we perform a non-recursive DFS traversal using a stack. We keep track of each node's parent node to prevent revisiting. This way, we build a post-order traversal list for bottom-up processing. Now, in reversed post-order, we compute the subtree size rooted in each node, and mark whether the subtree contains the honeypot. This aggregation is essential to make informed deci

```python
from collections import defaultdict, deque
n = int(input())
# adjancency list instead of a Node class - faster
tree = defaultdict(list)
for _ in range(n-1):
  p, c = map(int, input().split(" - "))
  tree[p].append(c)
  tree[c].append(p)
honeypot = int(input().strip())

# lookup lists
parent = [0] * (n + 1) # each node has one parent - except root which has 0
contains_honeypot = [False] * (n + 1)
subtree_size = [0] * (n + 1)
```

**Expected:** output can be calculated easily, subtracting the size of the largest subtree (that doesn't contain the honeypot) from the total number of nodes.

### analysis: Solving the challenge (command 2)

To start, we will parse our input data and keep track of the network tree using adjacency lists for better performance. Next, we perform a non-recursive DFS traversal using a stack. We keep track of each node's parent node to prevent revisiting. This way, we build a post-order traversal list for bottom-up processing. Now, in reversed post-order, we compute the subtree size rooted in each node, and mark whether the subtree contains the honeypot. This aggregation is essential to make informed deci

```python
post_order = []
stack = deque([1])
while stack:
  node = stack.pop()
  post_order.append(node)
  for neighbor in tree[node]:
    if neighbor == parent[node]: continue
    parent[neighbor] = node
    stack.append(neighbor)
```

**Expected:** output can be calculated easily, subtracting the size of the largest subtree (that doesn't contain the honeypot) from the total number of nodes.

### analysis: Solving the challenge (command 3)

To start, we will parse our input data and keep track of the network tree using adjacency lists for better performance. Next, we perform a non-recursive DFS traversal using a stack. We keep track of each node's parent node to prevent revisiting. This way, we build a post-order traversal list for bottom-up processing. Now, in reversed post-order, we compute the subtree size rooted in each node, and mark whether the subtree contains the honeypot. This aggregation is essential to make informed deci

```python
for node in reversed(post_order):
  subtree_size[node] = 1
  contains_honeypot[node] = node == honeypot
  for neighbor in tree[node]:
    if neighbor == parent[node]: continue
    subtree_size[node] += subtree_size[neighbor]
    contains_honeypot[node] |= contains_honeypot[neighbor]
```

**Expected:** output can be calculated easily, subtracting the size of the largest subtree (that doesn't contain the honeypot) from the total number of nodes.

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `coding/Honeypot/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/coding/Honeypot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
