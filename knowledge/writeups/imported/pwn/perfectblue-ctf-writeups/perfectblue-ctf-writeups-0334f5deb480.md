# algo auth

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2798CFAB54A9E636`
> Repository: perfectblue/ctf-writeups
> Original path: 2019/codegate-2019-quals/algo_auth/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/codegate-2019-quals/algo_auth/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2019
**Difficulty:** 

## Description

Public 2019 write-up for algo auth.

## Concept

Reproduce the documented solution for algo auth and recover the flag.

## Objective

Reproduce the documented solution for algo auth and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, pwntools

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
I like an algorithm

nc {target_ip} 15712
nc {target_ip} 15712

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** ==> Hi, I like an algorithm. So, i make a new authentication system.
==> It has a total of 100 stages.
==> Each stage gives a 7 by 7 matrix below sample.
==> Find the smallest path sum in matrix,
    by starting in any cell in the left column and finishing in any cell in the right column,

    and only moving up, down, and right.
==> The answer for the sample matrix is 12.
==> If you clear the entire stage, you will be able to authenticate.

[sample]
99 99 99 99 99 99 99
99 99 99 99 99 99 99
99 99 99 99 99 99 99
99 99 99 99 99 99 99
99  1  1  1 99  1  1
 1  1 99  1 99  1 99
99 99 99  1  1  1 99

If you want to start, type the G key within 10 seconds....>>

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
from pwn import *

from collections import defaultdict
from heapq import *

def dijkstra(edges, f, t):
    g = defaultdict(list)
    for l,r,c in edges:
        g[l].append((c,r))

    q, seen, mins = [(0,f,())], set(), {f: 0}
    while q:
        (cost,v1,path) = heappop(q)
        if v1 not in seen:
            seen.add(v1)
            path = (v1, path)
            if v1 == t: return (cost, path)

            for c, v2 in g.get(v1, ()):
                if v2 in seen: continue
                prev = mins.get(v2, None)
                next = cost + c
                if prev is None or next  0: # up
                dst = (x, y-1)
                edges.append((node_id(src), node_id(dst), mtx[dst[1]][dst[0]]))
            if y >> ')
    answers.append(bestweight)
    r.sendline(str(bestweight))
    print answers
    print ' '.join(map(str,answers))
    if 'STAGE 100' in stagehdr:
        r.interactive()
        print 'WOWee!'
        break
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** [82, 107, 120, 66, 82, 121, 65, 54, 73, 71, 99, 119, 77, 71, 57, 118, 84, 48, 57, 107, 88, 50, 111, 119, 81, 105, 69, 104, 73, 86, 57, 102, 88, 51, 86, 117, 89, 50, 57, 116, 90, 109, 57, 121, 100, 68, 82, 105, 98, 71, 86, 102, 88, 51, 77, 122, 89, 51, 86, 121, 97, 88, 82, 53, 88, 49, 57, 112, 99, 49, 57, 102, 98, 106, 66, 48, 88, 49, 56, 48, 88, 49, 57, 122, 90, 87, 78, 49, 99, 109, 108, 48, 101, 83, 69, 104, 73, 83, 69, 104]
82 107 120 66 82 121 65 54 73 71 99 119 77 71 57 118 84 48 57 107 88 50 111 119 81 105 69 104 73 86 57 102 88 51 86 117 89 50 57 116 90 109 57 121 100 68 82 105 98 71 86 102 88 51 77 122 89 51 86 121 97 88 82 53 88 49 57 112 99 49 57 102 98 106 66 48 88 49 56 48 88 49 57 122 90 87 78 49 99 109 108 48 101 83 69 104 73 83 69 104
[*] Switching to interactive mode
@@@@@ Congratz! Your answers are an answer
[*] Got EOF while reading in interactive

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
Python 2.7.15
Type "help", "copyright", "credits" or "license" for more information.
>>> a=[82, 107, 120, 66, 82, 121, 65, 54, 73, 71, 99, 119, 77, 71, 57, 118, 84, 48, 57, 107, 88, 50, 111, 119, 81, 105, 69, 104, 73, 86, 57, 102, 88, 51, 86, 117, 89, 50, 57, 116, 90, 109, 57, 121, 100, 68, 82, 105, 98, 71, 86, 102, 88, 51, 77, 122, 89, 51, 86, 121, 97, 88, 82, 53, 88, 49, 57, 112, 99, 49, 57, 102, 98, 106, 66, 48, 88, 49, 56, 48, 88, 49, 57, 122, 90, 87, 78, 49, 99, 109, 108, 48, 101, 83, 69, 104, 73, 83, 69, 104]
>>> x=''.join(map(chr,a))
>>> print x
'RkxBRyA6IGcwMG9vT09kX2owQiEhIV9fX3VuY29tZm9ydDRibGVfX3MzY3VyaXR5X19pc19fbjB0X180X19zZWN1cml0eSEhISEh'
>>> import base64
>>> base64.b64decode(x)
'FLAG : g00ooOOd_j0B!!!___uncomfort4ble__s3curity__is__n0t__4__security!!!!!'
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2019/codegate-2019-quals/algo_auth/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/codegate-2019-quals/algo_auth/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
