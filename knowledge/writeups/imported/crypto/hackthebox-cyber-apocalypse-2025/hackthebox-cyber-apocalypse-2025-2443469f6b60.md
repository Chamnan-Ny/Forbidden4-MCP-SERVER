# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C175426361848452`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: crypto/Copperbox/htb/solver.py
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/Copperbox/htb/solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

resultant eliminating x, p1.resultant(p2, x) doesn't work because of singular use this one or any other multivariate coppersmith solver

## Concept

resultant eliminating x, p1.resultant(p2, x) doesn't work because of singular use this one or any other multivariate coppersmith solver

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- crypto

## Tools

radare2, sage

## Phases

### analysis: Review the documented script

resultant eliminating x, p1.resultant(p2, x) doesn't work because of singular use this one or any other multivariate coppersmith solver

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
from sage.all import *
import re

p = 0x31337313373133731337313373133731337313373133731337313373133732ad
a = 0xdeadbeefdeadbeefdeadbeefdeadbeefdeadbeefdeadbeefdeadbeefdeadbeef
b = 0xdeadc0dedeadc0dedeadc0dedeadc0dedeadc0dedeadc0dedeadc0dedeadc0de

def lcg(x, a, b):
    while True:
        yield (x := a*x + b)
        
trunc = 48
F = GF(p)

with open('output.txt') as o:
    h1 = int(o.readline().split(' = ')[1])
    h2 = int(o.readline().split(' = ')[1])

x, e1, e2 = polygens(F, 'x, e1, e2')
sym_gen = lcg(x, a, b)
p1 = next(sym_gen) - ((h1<<trunc) + e1)*next(sym_gen)
p2 = next(sym_gen) - ((h2<<trunc) + e2)*next(sym_gen)

R2 = F['e1, e2']
# resultant eliminating x, p1.resultant(p2, x) doesn't work
# because of singular
rel = R2(str(p1.sylvester_matrix(p2, x).det()))

# use this one or any other multivariate coppersmith solver
load('https://raw.githubusercontent.com/defund/coppersmith/refs/heads/master/coppersmith.sage')

e1, e2 = small_roots(rel, (1<<trunc, 1<<trunc))[0]
root = p1(e1=e1).univariate_polynomial().roots()[0][0]
flag = int(root).to_bytes(32, 'big')

print(re.search(rb'(<REDACTED_FLAG>', flag).group(1).decode())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `crypto/Copperbox/htb/solver.py`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/Copperbox/htb/solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
