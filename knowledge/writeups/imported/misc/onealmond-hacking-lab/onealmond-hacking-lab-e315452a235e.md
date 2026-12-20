# baby meadows

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C950BFA458256564`
> Repository: onealmond/hacking-lab
> Original path: circlecitycon-2021/baby-meadows/writeup.md
> Source: https://github.com/onealmond/hacking-lab/blob/631e615944add02db3c2afef47bf1de7171eb065/circlecitycon-2021/baby-meadows/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Circlecitycon 2021
**Difficulty:** 

## Description

Seeded-random number generator in Python give same sequence everytime. Using this feature, the random number sequence used to calculate cipher text was known. Assume r = pow(g, random.randrange(2, p-1), p), iterate through all possible characters to find plaintext that makes m * r % plaintext == cipher. In the end the script bring up the flag *<REDACTED_FLAG>*.

## Concept

Seeded-random number generator in Python give same sequence everytime. Using this feature, the random number sequence used to calculate cipher text was known. Assume r = pow(g, random.randrange(2, p-1), p), iterate through all possible characters to find plaintext that makes m * r % plaintext == cipher. In the end the script bring up the flag *<REDACTED_FLAG>*.

## Objective

Reproduce the documented solution for baby meadows and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
>>> import random
>>> random.seed(100)
>>> random.randint(1,100)
19
>>> random.randint(1,100)
59
>>> random.randint(1,100)
59
>>> random.randint(1,100)
99
>>> random.randint(1,100)
23
>>> random.seed(100)
>>> random.randint(1,100)
19
>>> random.randint(1,100)
59
>>> random.randint(1,100)
59
>>> random.randint(1,100)
99
>>> random.randint(1,100)
23
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
for c in ciphers:
    r = pow(g, random.randrange(2, p-1), p)
    for a in range(33, 127):
        if a * r % p == c:
            flag += chr(a)
            break

print(flag)
```

## Source

- Repository: `onealmond/hacking-lab`
- Path: `circlecitycon-2021/baby-meadows/writeup.md`
- Commit: `631e615944add02db3c2afef47bf1de7171eb065`
- URL: https://github.com/onealmond/hacking-lab/blob/631e615944add02db3c2afef47bf1de7171eb065/circlecitycon-2021/baby-meadows/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
