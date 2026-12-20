# Qui est-ce ?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3EAB92AF51247A86`
> Repository: apoirrier/CTFs-writeups
> Original path: FCSC2022/Hardware/QuiEstCe.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Hardware/QuiEstCe.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** FCSC 2022
**Difficulty:** 

## Description

By analysing the circuit, we can see that there is a induction relation:

## Concept

Reproduce the documented solution for Qui est-ce ? and recover the flag.

## Objective

Reproduce the documented solution for Qui est-ce ? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Analysis
- Solution

## Tools

python

## Phases

### analysis: Analysis

By analysing the circuit, we can see that there is a induction relation:

Documented artifact:
x[i] = y[i] ^ (x[i-2] & (1 - x[i-1]))

### exploitation: Solution

I solved the system of equations by bruteforcing the first 2 bits, then computing the rest with the induction relation and verifying if it holds for the first 2 bits. Flag:

```python
y = 8549048879922979409
y = [(y & (1 > i for i in range(63)]

def convert(x):
    ret = 0
    for i in range(63):
        ret += (x[i] >1
    for i in range(2,63):
        x[i] = y[i] ^ (x[i-2] & (1 - x[i-1]))

    if (y[0] == x[0] ^ (x[61] & (1 - x[62]))) and (y[1] == x[1] ^ (x[62] & (1 - x[0]))):
        return x
    return None

for i in range(4):
    x = trying(i)
    if x is not None:
        break
print(convert(x))
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `FCSC2022/Hardware/QuiEstCe.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Hardware/QuiEstCe.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
