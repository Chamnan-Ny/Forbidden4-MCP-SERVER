# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-342B063B2D162B3A`
> Repository: UofTCTF/uoftctf-2026-chals-public
> Original path: guessthenumber/solve/solve.py
> Source: https://github.com/UofTCTF/uoftctf-2026-chals-public/blob/8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac/guessthenumber/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Uoftctf 2026 Chals Public
**Difficulty:** 

## Description

"arg1":{"op":"**", "arg1":2, "arg2":int(2**25)},

## Concept

"arg1":{"op":"**", "arg1":2, "arg2":int(2**25)},

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- miscellaneous

## Tools

pwntools

## Phases

### analysis: Review the documented script

"arg1":{"op":"**", "arg1":2, "arg2":int(2**25)},

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
from pwn import *

MAX_NUM = 1=", "arg1":"x", "arg2":((min + 2*(max-min)//4))}, 
                     "arg2":{"op":"and", 
                             "arg1":{"op":"**", "arg1":2, "arg2":int(2**25)},
                             "arg2":{"op":"<", "arg1":"x", "arg2":((min + 3*(max-min)//4))}}}}
                             
    t1 = time.time()
    r.sendlineafter(b'Input your expression', str(expr))
    res = r.recvuntil(b'!')
    t2 = time.time()
    print(t2- t1, res)
    if b'Yes' in res:
        if t2-t1 < 0.3:
            max =  (min + (max-min)//4) - 1
            continue
        else:
            min, max = ((min + 2*(max-min)//4)), ((min + 3*(max-min)//4)) - 1
            continue
    else:
        if t2-t1 < 0.3:
            min, max = (min + (max-min)//4), (min + 2*(max-min)//4) - 1
            continue
        else:
            min = min + (3*(max-min)//4)
print(min, max, max-min)
r.sendline(str(min))
r.interactive()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `UofTCTF/uoftctf-2026-chals-public`
- Path: `guessthenumber/solve/solve.py`
- Commit: `8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac`
- URL: https://github.com/UofTCTF/uoftctf-2026-chals-public/blob/8519e2bb29b3e49b0e48a2078728f9fc6e6cb0ac/guessthenumber/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
