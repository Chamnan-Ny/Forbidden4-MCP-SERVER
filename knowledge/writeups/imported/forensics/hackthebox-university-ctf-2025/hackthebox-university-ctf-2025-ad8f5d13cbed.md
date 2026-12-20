# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D2110607979FDACF`
> Repository: hackthebox/university-ctf-2025
> Original path: coding/Bauble Sort/README.md
> Source: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/coding/Bauble%20Sort/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** University CTF 2025
**Difficulty:** 

## Description

Bauble Sort ​ 18th December 2025 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Easy

## Concept

Bauble Sort ​ 18th December 2025 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Easy

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Parsing structured text input
- Custom sorting with multiple criteria
- Writing efficient code that scales to large input sizes

## Tools

python

## Phases

### analysis: Solving the challenge

This challenge is a multi-key sorting problem. Each bauble must be ordered according to three criteria, applied in strict priority order: 1. Sparkle power, descending 2. Stability, ascending 3. Identifier, alphabetically The most important observation is that once all input has been parsed into a structured form, the problem is essentially solved by a single sort operation. Python's built-in sort() function is stable, fast, and allows us to define an explicit key that encodes all three rules at

```python
N = int(input())
baubles = []
```

**Expected:** identifier: sparkle , stability

### analysis: Solving the challenge (command 2)

This challenge is a multi-key sorting problem. Each bauble must be ordered according to three criteria, applied in strict priority order: 1. Sparkle power, descending 2. Stability, ascending 3. Identifier, alphabetically The most important observation is that once all input has been parsed into a structured form, the problem is essentially solved by a single sort operation. Python's built-in sort() function is stable, fast, and allows us to define an explicit key that encodes all three rules at

```python
for _ in range(N):
    line = input()
    name = line.split(":")[0]
    sparkle = int(line.split(": ")[1].split(",")[0])
    stability = int(line.split(": ")[1].split(",")[1])
    baubles.append((name, sparkle, stability))
```

**Expected:** identifier: sparkle , stability

### analysis: Solving the challenge (command 3)

This challenge is a multi-key sorting problem. Each bauble must be ordered according to three criteria, applied in strict priority order: 1. Sparkle power, descending 2. Stability, ascending 3. Identifier, alphabetically The most important observation is that once all input has been parsed into a structured form, the problem is essentially solved by a single sort operation. Python's built-in sort() function is stable, fast, and allows us to define an explicit key that encodes all three rules at

Documented artifact:
[
  ("starwishbell_01f106", 10, 3),
  ("tinselflaredrop_7a0b68", 10, 1),
  ("glimmerglowheart_a00165", 7, 0),
  ...
]

**Expected:** identifier: sparkle , stability

## Source

- Repository: `hackthebox/university-ctf-2025`
- Path: `coding/Bauble Sort/README.md`
- Commit: `9b92e41b064dcb366cb530282f6cd6bcb5e95522`
- URL: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/coding/Bauble%20Sort/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
