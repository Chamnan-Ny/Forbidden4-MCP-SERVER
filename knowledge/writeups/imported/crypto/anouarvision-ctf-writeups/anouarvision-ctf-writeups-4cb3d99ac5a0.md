# Extended GCD

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5B8F6D55379E5637`
> Repository: AnouarVision/ctf-writeups
> Original path: CryptoHack/General/Mathematics/ExtendedGCD/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/CryptoHack/General/Mathematics/ExtendedGCD/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Using the two primes $p = 26513,\ q = 32321$, find the integers $x, y$ such that $p \cdot x + q \cdot y = \gcd(p, q)$. Enter whichever of $x$ and $y$ is the lower number as the flag.

## Concept

Reproduce the documented solution for Extended GCD and recover the flag.

## Objective

Reproduce the documented solution for Extended GCD and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Script
- Flag

## Tools

python

## Phases

### analysis: Script

Perform the documented Script step.

```python
#!/usr/bin/env python3

def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    gcd, x1, y1 = extended_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return gcd, x, y

p = 26513
q = 32321

gcd, x, y = extended_gcd(p, q)

print(f"gcd({p}, {q}) = {gcd}")
print(f"x = {x}")
print(f"y = {y}")
print(f"Verification: {p}*{x} + {q}*{y} = {p*x + q*y}")
print(f"Flag: {min(x, y)}")
```

### flag_recovery: Flag

Perform the documented Flag step.

**Expected:** -8404

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `CryptoHack/General/Mathematics/ExtendedGCD/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/CryptoHack/General/Mathematics/ExtendedGCD/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
