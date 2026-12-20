# El Camino del Elegido

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4FA28A1EB110B939`
> Repository: hax1ng/Incognito-7.0-Writeups
> Original path: forensics/El_Camino_del_Elegido/writeup.md
> Source: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/forensics/El_Camino_del_Elegido/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

A 1-million-node graph hides a secret path through nodes whose IDs are multiples of 1337 (the determinant of a matrix given in echo.png). The edge weights between consecutive chosen nodes are ASCII values that spell the flag.

## Concept

Reproduce the documented solution for El Camino del Elegido and recover the flag.

## Objective

Reproduce the documented solution for El Camino del Elegido and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- What We're Given
- The Directory Name
- The Matrix Image
- The Matrix Image (command 2)

## Tools

python, file, exiftool

## Phases

### analysis: What We're Given

The challenge directory contains four artifacts: rules.txt — a short poem, the "flavor text" for the challenge echo.png — an image showing a 3x3 matrix M nodes.json — a 458 MB graph with 1,000,000 nodes on a 1000×1000 coordinate grid The directory name itself — YSBtb2QgYiA9IDA That last one is easy to miss. It's sitting right there as the folder name, but most solvers probably never thought to look at it. The challenge description's flavor text (from rules.txt) reads: Three phrases immediately s

Documented artifact:
In the lattice of six-fold grace, a million souls reside.
Most wander lost in fractured space, where false connections hide.

The path of triumph, a slender thread, is not for all to see.
It follows a rhythm, a constant creed.

A numerical echo, a hidden key, unlocks the narrow way.
Ignore the noise, and you will be free, to see the light of day.

**Expected:** showing a 3x3 matrix M nodes.

### analysis: The Directory Name

Before touching any files, let's look at that folder name. YSBtb2QgYiA9IDA looks like base64 (alphanumeric, length is a multiple of 4, ends cleanly). There it is — the filtering condition. Some a mod b = 0. We need to figure out what a and b are.

```bash
echo "YSBtb2QgYiA9IDA" | base64 -d
a mod b = 0
```

### analysis: The Matrix Image

The image shows: The challenge calls it an "echo" and describes it as a "hidden key." The natural thing to compute for a matrix is its determinant. Let's do that via cofactor expansion along the first row: 1337. As in "leet." That's not an accident — that's the challenge authors telling you exactly what number to use. Combined with the base64 hint a mod b = 0, the condition we need is:

Documented artifact:
⎛  7   233   95 ⎞
M = ⎜  0   191   -4 ⎟
    ⎝  7   233   96 ⎠

**Expected:** shows: The challenge calls it an "echo" and describes it as a "hidden key.

### analysis: The Matrix Image (command 2)

The image shows: The challenge calls it an "echo" and describes it as a "hidden key." The natural thing to compute for a matrix is its determinant. Let's do that via cofactor expansion along the first row: 1337. As in "leet." That's not an accident — that's the challenge authors telling you exactly what number to use. Combined with the base64 hint a mod b = 0, the condition we need is:

Documented artifact:
det(M) = 7 * (191*96 - (-4)*233)
       - 233 * (0*96 - (-4)*7)
       + 95 * (0*233 - 191*7)

       = 7 * (18336 + 932) - 233 * (0 + 28) + 95 * (0 - 1337)
       = 7 * 19268 - 233 * 28 + 95 * (-1337)
       = 134876 - 6524 - 127015
       = 1337

**Expected:** shows: The challenge calls it an "echo" and describes it as a "hidden key.

### analysis: The Matrix Image (command 3)

The image shows: The challenge calls it an "echo" and describes it as a "hidden key." The natural thing to compute for a matrix is its determinant. Let's do that via cofactor expansion along the first row: 1337. As in "leet." That's not an accident — that's the challenge authors telling you exactly what number to use. Combined with the base64 hint a mod b = 0, the condition we need is:

Documented artifact:
node_id % 1337 == 0

**Expected:** shows: The challenge calls it an "echo" and describes it as a "hidden key.

### analysis: The Graph

nodes.json is 458 MB — not something you want to eyeball manually. Each node entry looks like: Nodes sit on a 1000×1000 grid and most have between 7–12 neighbors. The poem says "six-fold grace" (likely 6-connectivity base) plus diagonal and bonus connections to create the noise. Crucially, 10 nodes in the entire graph have exactly 12 neighbors — slightly more connected than the rest. These turn out to all satisfy node_id % 1337 == 0. That's one of the signals pointing toward the right modulus if

**Expected:** {
  "id": 42,
  "coords": [x, y],
  "neighbors": [
    {"to": 17, "weight": 105},
    {"to": 83, "weight": 73},
    ...
  ]
}

### exploitation: Building the Exploit

The solve script needs to: 1. Parse the 458 MB JSON (the slow part — stream it if you can) 2. Filter nodes where node_id % 1337 == 0 3. Sort those nodes by ID to get them in order (1337, 2674, ...) 4. For each consecutive pair, find the edge between them and read its weight 5. Convert weights to ASCII characters Here's the core logic: Breaking down the key parts: node['id'] % 1337 == 0 — this is the filter. We're applying the a mod b = 0 condition from the directory name, using 1337 (det(M)) as

**Expected:** import json

# Load the graph — this takes a while with 1M nodes
with open('nodes.json') as f:
    graph = json.load(f)

# Step 1: build a lookup dict for fast neighbor access
node_map = {node['id']: node for node in graph}

# Step 2: find all chosen nodes (id % 1337 == 0)
chosen = sorted(
    [node['id'] for node in graph if node['id'] % 1337 == 0]
)
# chosen = [1337, 2674, 4011, ..., 73535]  — exactly 55 nodes

# Step 3: walk the chain and read edge weights
flag_chars = []
for i in range(len(chosen) - 1):
    src_id = chosen[i]
    dst_id = chosen[i + 1]
    
    src_node = node_map[src_id]
    
    # Find the edge from src to dst
    for edge in src_node['neighbors']:
        if edge['to'] == dst_id:
            flag_chars.append(chr(edge['weight']))
            break

flag = ''.join(flag_chars)
print(flag)

### analysis: Running It

Note: loading nodes.json takes a noticeable amount of time due to its size (~458 MB). If you're impatient, you can use ijson to stream the file instead of loading it all at once — but given we only need to make one pass, the simple approach works fine.

```bash
python3 solve.py
```

## Lessons Learned

- The poem hints at "a constant creed" → there's a modular pattern
- The matrix image → compute det(M) = 1337 → that's the modulus
- The folder name in base64 → a mod b = 0 → confirms the filter type

## Source

- Repository: `hax1ng/Incognito-7.0-Writeups`
- Path: `forensics/El_Camino_del_Elegido/writeup.md`
- Commit: `a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c`
- URL: https://github.com/hax1ng/Incognito-7.0-Writeups/blob/a5bcd4851cd6ec9cf7ba505d371c786f09d6c92c/forensics/El_Camino_del_Elegido/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
