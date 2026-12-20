# BBB

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FBD45586C4DD24D3`
> Repository: justcatthefish/ctf-writeups
> Original path: 2022-11-12-SECCONQuals/BBB/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/BBB/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2022 11 12 SECCONQuals
**Difficulty:** 

## Description

Public 2022 11 12 secconquals write-up for BBB.

## Concept

Public 2022 11 12 secconquals write-up for BBB.

## Objective

Reproduce the documented solution for BBB and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```text
def generate_key(rng, seed):
    e = rng(seed)
    while True:
        for _ in range(randint(10,100)):
            e = rng(e)
        p = getPrime(1024)
        q = getPrime(1024)
        phi = (p-1)*(q-1)
        if gcd(e, phi) == 1:
            break

    n = p*q
    return (n, e)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
11 = 11^2 + a*11 + b

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
b = 11 - 11^2 - a*11

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
11 = x^2 + a*x + b

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2022-11-12-SECCONQuals/BBB/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/BBB/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
