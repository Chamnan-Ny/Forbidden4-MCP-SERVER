# maze (re)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A14BF5565603B63`
> Repository: ByteBandits/writeups
> Original path: csaw-finals-2021/reverse/maze/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/csaw-finals-2021/reverse/maze/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CSAW Finals 2021
**Difficulty:** 

## Description

Public csaw finals 2021 write-up for maze (re).

## Concept

Reproduce the documented solution for maze (re) and recover the flag.

## Objective

Reproduce the documented solution for maze (re) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/4 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, pwntools, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** [csaw2021-fin] file maze_public
maze_public: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), statically linked, stripped

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
sys_write(1u, buf, 0x1AuLL);
sys_read(0, input, 0x64uLL);
x = sub_403EB6(input); // use r15 as return
if (x == 0x40){
    v2 = sys_write(1u, aWellDonePlease, 0x3BuLL);
} else {
    v2 = sys_write(1u, aTryAgain, 0xCuLL);
}
sys_exit(1);
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
In [3]: e = ELF("maze_public")
    Arch:     amd64-64-little
    RELRO:    No RELRO
    Stack:    No canary found
    NX:       NX disabled
    PIE:      No PIE (0x400080)
    RWX:      Has RWX segments

In [4]: e.read(0x403EB6, 0x403F83-0x403EB6) == e.read(0x403F83, 0x404050-0x403F83)
Out[4]: True
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
inp = "12345"
mp = [(-2, 1), (-1, 2), (1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1)]
r15 = 0
curr = 51
for i in inp:
    r15 += 1
    movx, movy = mp[ord(i)-ord("1")]
    curr += movx*12 + movy
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
g = [[] for i in range(96)]
print("strict graph x {")
for i in range(96):
    if z[i][1]!=72:
        continue
    for j in mp:
        movx, movy = j
        dst = i + movx*12 + movy
        if dst >= 0 and dst < 96 and z[dst][1]==72:
            print("%d -- %d" % (i, dst))
            g[i].append(dst)
print("}")
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
import networkx as nx
import sys
def hamilton(G):
    F = [(G,['35'])]
    n = G.number_of_nodes()
    while F:
        graph,path = F.pop()
        confs = []
        neighbors = (node for node in graph.neighbors(path[-1])
                     if node != path[-1]) #exclude self loops
        for neighbor in neighbors:
            conf_p = path[:]
            conf_p.append(neighbor)
            conf_g = nx.Graph(graph)
            conf_g.remove_node(path[-1])
            confs.append((conf_g,conf_p))
        for g,p in confs:
            if len(p)==n:
                return p
            else:
                F.append((g,p))
    return None

g = nx.drawing.nx_agraph.read_dot("./a.dot")
path = hamilton(g)
print(path)
mp = [(-2, 1), (-1, 2), (1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1)]
mpd = [-23, -10, 14, 25, 23, 10, -14, -25]
last = 0
for i in path:
    u = int(i)
    u = (u//8)*12 + (u%8)
    # print(u, file=sys.stderr)
    if last != 0:
        print(mpd.index(u-last)+1,end="")
    last = u
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `csaw-finals-2021/reverse/maze/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/csaw-finals-2021/reverse/maze/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
