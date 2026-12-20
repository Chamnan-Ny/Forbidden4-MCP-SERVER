# Shuffled

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4958B2EA4769477C`
> Repository: apoirrier/CTFs-writeups
> Original path: FCSC2022/Crypto/Shuffled.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Crypto/Shuffled.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** FCSC 2022
**Difficulty:** 

## Description

As the seed is set, there are actually only 256 possible permutations, so we can test them all, invert them and find which one gives a flag starting with FCSC. Flag:

## Concept

Reproduce the documented solution for Shuffled and recover the flag.

## Objective

Reproduce the documented solution for Shuffled and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

As the seed is set, there are actually only 256 possible permutations, so we can test them all, invert them and find which one gives a flag starting with FCSC. Flag:

```python
import random

shuffled = list(open("output.txt", "r").read().strip())
N = len(shuffled)
flag = [""]*N
for i in range(257):
    s = list(range(N))
    random.seed(i)
    random.shuffle(s)
    for j in range(N):
        flag[s[j]] = shuffled[j]
    if flag[:4] == ["F", "C", "S", "C"]:
        print("".join(flag))
        break
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `FCSC2022/Crypto/Shuffled.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Crypto/Shuffled.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
