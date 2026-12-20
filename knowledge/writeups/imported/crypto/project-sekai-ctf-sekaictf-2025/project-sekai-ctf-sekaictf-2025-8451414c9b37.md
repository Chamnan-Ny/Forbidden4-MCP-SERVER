# solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AD405DF0A9542203`
> Repository: project-sekai-ctf/sekaictf-2025
> Original path: crypto/i-dream-of-genni/solution/solve.py
> Source: https://github.com/project-sekai-ctf/sekaictf-2025/blob/683dd81ae520581add40ec21c4819866e28cbde4/crypto/i-dream-of-genni/solution/solve.py
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Sekaictf 2025
**Difficulty:** 

## Description

this script prints out two solutions: 49228443, 9773647 39876877, 9564546 the second one is from the image, so we use the first one

## Concept

this script prints out two solutions: 49228443, 9773647 39876877, 9564546 the second one is from the image, so we use the first one

## Objective

Use the documented solution script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solution
- crypto

## Phases

### analysis: Review the documented script

this script prints out two solutions: 49228443, 9773647 39876877, 9564546 the second one is from the image, so we use the first one

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solution

Run the documented solution script with challenge-specific values.

```python
pairs = [(x,y) for x in range(1,10) for y in range(1,10) if x*y >= 10]

def multwo(i, j, digits):
    s, mul = 0, 1
    for z in range((digits+1)//2):
        s += (i % 10) * (j % 10) * mul
        i, j, mul = i // 10, j // 10, mul * 100
    return s

def process(x, y, digits, N = 7):
    if digits == N:
        n1 = x*y - multwo(x,y,N*2)
        n2 = 10**N * (10**N - y)
        if n1 < 10 * n2 and n1 % n2 == 0:
            print(f'{n1//n2}{x}, {y}')
        return       
    mul = 10**digits
    for a, b in pairs:
        x2 = a*mul + x
        y2 = b*mul + y
        if (multwo(x2, y2, digits+1) - x2*y2) % (10*mul) == 0:
            process(x2, y2, digits+1)

process(0,0,0)

# this script prints out two solutions:
# 49228443, 9773647
# 39876877, 9564546
# the second one is from the image, so we use the first one
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `project-sekai-ctf/sekaictf-2025`
- Path: `crypto/i-dream-of-genni/solution/solve.py`
- Commit: `683dd81ae520581add40ec21c4819866e28cbde4`
- URL: https://github.com/project-sekai-ctf/sekaictf-2025/blob/683dd81ae520581add40ec21c4819866e28cbde4/crypto/i-dream-of-genni/solution/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
