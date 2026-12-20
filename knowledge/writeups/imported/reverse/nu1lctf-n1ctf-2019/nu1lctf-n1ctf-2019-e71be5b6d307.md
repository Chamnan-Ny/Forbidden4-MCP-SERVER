# pow solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3EA806C0B0A32D27`
> Repository: Nu1LCTF/n1ctf-2019
> Original path: RE/interpreter/distrib/pow_solver.py
> Source: https://github.com/Nu1LCTF/n1ctf-2019/blob/1e6876d34a3150e5a86d47447d7ce134001dd10e/RE/interpreter/distrib/pow_solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** N 1 CTF 2019
**Difficulty:** 

## Description

!/usr/bin/env python2 -*- coding: utf-8 -*-

## Concept

!/usr/bin/env python2 -*- coding: utf-8 -*-

## Objective

Use the documented pow solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- pow solver
- reverse_engineering
- Python

## Tools

python

## Phases

### analysis: Review the documented script

!/usr/bin/env python2 -*- coding: utf-8 -*-

**Expected:** The script's inputs and assumptions match the target.

### exploitation: pow solver

Run the documented pow solver script with challenge-specific values.

```python
#!/usr/bin/env python2
# -*- coding: utf-8 -*-

import hashlib, string, struct, sys

def solve_pow(chal, n):
  r = 0
  while True:
    s = chal + struct.pack("<Q", r)
    h = int(hashlib.sha256(s).hexdigest(), 16)
    if h % (2 ** n) == 0:
      break
    r += 1
  return r

if __name__ == '__main__':
  if len(sys.argv) != 3:
    print 'Usage: python pow.py chal n'
    sys.exit(1)
  result = solve_pow(sys.argv[1], int(sys.argv[2]))
  print result
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nu1LCTF/n1ctf-2019`
- Path: `RE/interpreter/distrib/pow_solver.py`
- Commit: `1e6876d34a3150e5a86d47447d7ce134001dd10e`
- URL: https://github.com/Nu1LCTF/n1ctf-2019/blob/1e6876d34a3150e5a86d47447d7ce134001dd10e/RE/interpreter/distrib/pow_solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
