# Discrete Logarithm Problem - Brute Force

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-36E26F636536E079`
> Repository: ashutosh1206/Crypton
> Original path: Discrete-Logarithm-Problem/README.md
> Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Discrete-Logarithm-Problem/README.md#brute-force
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

In this algorithm all you have to do is iterate over all the possible values of x starting from i=2 to i=p-2 and check in each iteration if . As soon as the condition hits true, return the corresponding value of i as x. Polynomial time complexity:

## Concept

In this algorithm all you have to do is iterate over all the possible values of x starting from i=2 to i=p-2 and check in each iteration if . As soon as the condition hits true, return the corresponding value of i as x. Polynomial time complexity:

## Objective

Apply the documented Brute Force technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- In this algorithm all you have to do is iterate over all the possible values of x starting from i=2 to i=p-2 and check in each iteration if . As soon as the condition hits true, re
- Brute Force

## Tools

python

## Phases

### analysis: Recognize Brute Force

In this algorithm all you have to do is iterate over all the possible values of x starting from i=2 to i=p-2 and check in each iteration if . As soon as the condition hits true, return the corresponding value of i as x. Polynomial time complexity:

### exploitation: Brute Force

Apply the documented brute force technique with challenge-specific parameters and inspect the result.

```python
def brute_dlp(g, y, p):
    mod_size = len(bin(p-1)[2:])

    print "[+] Using Brute Force algorithm to solve DLP"
    print "[+] Modulus size: " + str(mod_size) + ". Warning! Brute Force is not efficient\n"

    sol = pow(g, 2, p)
    if sol == y:
        return 2
    if y == 1:
        return p-1
    if y == g:
        return 1
    for i in range(3, p-1):
        sol = sol*g % p
        if sol == y:
            return i
    return None
```

## Source

- Repository: `ashutosh1206/Crypton`
- Path: `Discrete-Logarithm-Problem/README.md`
- Commit: `30c090647c110cf76c068e4b1fdfd158032b44a6`
- URL: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Discrete-Logarithm-Problem/README.md#brute-force
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Discrete-Logarithm-Problem/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
