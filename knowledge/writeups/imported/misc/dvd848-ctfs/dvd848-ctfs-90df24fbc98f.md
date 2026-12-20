# Data Science 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-306A9108677E5E42`
> Repository: Dvd848/CTFs
> Original path: 2021_Shabak/Data_Science_3.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Shabak/Data_Science_3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2021 Shabak
**Difficulty:** 

## Description

For this flag, we'll look for the largest internal clique of hosts. In other words, we're searching for the largest "sub-network" in our corporation where all hosts are communicating with each other. We'll use the reference code from here to identify the clique. Output: We'll export to CSV: And we got our third flag:

## Concept

For this flag, we'll look for the largest internal clique of hosts. In other words, we're searching for the largest "sub-network" in our corporation where all hosts are communicating with each other. We'll use the reference code from here to identify the clique. Output: We'll export to CSV: And we got our third flag:

## Objective

Reproduce the documented solution for Data Science 3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python

## Phases

### exploitation: Solution:

For this flag, we'll look for the largest internal clique of hosts. In other words, we're searching for the largest "sub-network" in our corporation where all hosts are communicating with each other. We'll use the reference code from here to identify the clique. Output: We'll export to CSV: And we got our third flag:

```python
import networkx
from networkx.algorithms.approximation.clique import large_clique_size 
from collections import Counter

internal_edges_all = df[
  df['src_int'] & df['dst_int']
].drop_duplicates(['src_ip', 'dst_ip', 'dst_port'])
internal_ports = internal_edges_all.dst_port.unique()

port_upper_bounds = []
for p in internal_ports:
   internal_edges = internal_edges_all\
      .pipe(lambda x: x[x['dst_port'] == p])\
      .drop_duplicates(['src_ip', 'dst_ip'])
   edges = set()
   for l, r in zip(internal_edges.src_ip, internal_edges.dst_ip):
      k = min((l, r), (r, l))
      edges.add(k)
   degrees = Counter()
   for (l, r) in edges:
      degrees[l] += 1
      degrees[r] += 1
   max_clique_size = 0
   min_degrees = len(degrees)
   for idx, (node, degree) in enumerate(degrees.most_common()):
      min_degrees = min(min_degrees, degree)
      if min_degrees >= idx:
         max_clique_size = max(max_clique_size, idx+1)
      if min_degrees  max_clique_upper_bound: break
    internal_edges = internal_edges_all\
        .pipe(lambda x: x[x['dst_port'] == p])\
        .drop_duplicates(['src_ip', 'dst_ip'])
    internal_nodes = set(internal_edges.src_ip) | set(internal_edges.dst_ip)
    G = networkx.Graph()
    G.add_nodes_from(internal_nodes)
    for l, r in zip(internal_edges.src_ip, internal_edges.dst_ip):
        G.add_edge(l, r)        
    _size = large_clique_size(G) 
    if curr_max_clique < _size:
        curr_max_clique = _size
        max_port = p
        max_clique_G = G

max_clique_ips = networkx.algorithms.approximation.clique.max_clique(max_clique_G)
max_clique_ips
```

### exploitation: Solution: (command 2)

For this flag, we'll look for the largest internal clique of hosts. In other words, we're searching for the largest "sub-network" in our corporation where all hosts are communicating with each other. We'll use the reference code from here to identify the clique. Output: We'll export to CSV: And we got our third flag:

Documented artifact:
{'{target_ip}',
 '{target_ip}',
 '{target_ip}',
 '{target_ip}',
 '{target_ip}',
 '{target_ip}',
 '{target_ip}',
 '{target_ip}',
 '{target_ip}',
 '{target_ip}',
 '{target_ip}'}

### exploitation: Solution: (command 3)

For this flag, we'll look for the largest internal clique of hosts. In other words, we're searching for the largest "sub-network" in our corporation where all hosts are communicating with each other. We'll use the reference code from here to identify the clique. Output: We'll export to CSV: And we got our third flag:

```python
pd.DataFrame(max_clique_ips).to_csv("flag_c.csv", index = False, header = ["ip"])
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_Shabak/Data_Science_3.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Shabak/Data_Science_3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
