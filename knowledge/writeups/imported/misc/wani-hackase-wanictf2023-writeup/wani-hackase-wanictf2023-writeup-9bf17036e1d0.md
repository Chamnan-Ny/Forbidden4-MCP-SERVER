# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA6D31B7661A5978`
> Repository: wani-hackase/wanictf2023-writeup
> Original path: cry/fusion/solver/solve.py
> Source: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/cry/fusion/solver/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

split p and q from r recover p and q decrypt

## Concept

split p and q from r recover p and q decrypt

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- miscellaneous

## Phases

### analysis: Review the documented script

split p and q from r recover p and q decrypt

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
with open("output.txt") as f:
    n = int(f.readline().split()[-1])
    e = int(f.readline().split()[-1])
    encrypt = int(f.readline().split()[-1])
    r = int(f.readline().split()[-1])

# split p and q from r
pq = []
mask = int("55" * 128, 16)
pq.append(r & mask)
mask  pq[1]:
    pq[0], pq[1] = pq[1], pq[0]

# recover p and q
for bit in range(0, 8 * 128 + 1):
    target = int(bit % 2 == 0)
    candidate = pq[target] + (1 << bit)
    mask = int("1" * (bit + 1), 2)
    n_sub = n & mask
    if (candidate * pq[target - 1]) & mask == n_sub:
        pq[target] = candidate
assert pq[0] * pq[1] == n

# decrypt
phi = (pq[0] - 1) * (pq[1] - 1)
d = pow(e, -1, phi)
plain = pow(encrypt, d, n)
print(plain.to_bytes(64, byteorder="big").decode())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `wani-hackase/wanictf2023-writeup`
- Path: `cry/fusion/solver/solve.py`
- Commit: `39978054d5e1d7682d79daf8da2ffa1b2cf059cb`
- URL: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/cry/fusion/solver/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
