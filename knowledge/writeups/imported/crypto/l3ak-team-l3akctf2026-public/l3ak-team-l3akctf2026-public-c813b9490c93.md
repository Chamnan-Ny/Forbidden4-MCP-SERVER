# BabyLCG Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2BC9ACFB4B4C61A4`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: crypto/Baby-LCG/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/crypto/Baby-LCG/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

Given 3 successive outputs of a Linear Congruential Generator, we can directly solve for the hidden multiplier a by computing the difference between consecutive outputs to eliminate the constant term c: Flag: <REDACTED_FLAG>

## Concept

Given 3 successive outputs of a Linear Congruential Generator, we can directly solve for the hidden multiplier a by computing the difference between consecutive outputs to eliminate the constant term c: Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for BabyLCG Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Author: aresinheaven
- Author: aresinheaven (command 2)
- Author: aresinheaven (command 3)

## Tools

python

## Phases

### analysis: Author: aresinheaven

Given 3 successive outputs of a Linear Congruential Generator, we can directly solve for the hidden multiplier a by computing the difference between consecutive outputs to eliminate the constant term c: Flag: <REDACTED_FLAG>

```python
a = (((s2-s1)%m) * pow((s1-s0)%m, -1, m)) % m
```

### analysis: Author: aresinheaven (command 2)

Given 3 successive outputs of a Linear Congruential Generator, we can directly solve for the hidden multiplier a by computing the difference between consecutive outputs to eliminate the constant term c: Flag: <REDACTED_FLAG>

```python
c = (s2-a*s1) % m
```

### analysis: Author: aresinheaven (command 3)

Given 3 successive outputs of a Linear Congruential Generator, we can directly solve for the hidden multiplier a by computing the difference between consecutive outputs to eliminate the constant term c: Flag: <REDACTED_FLAG>

```python
key = (a*s2 + c) % m
flag_int = key ^ ct
flag = long_to_bytes(flag_int).decode()
print(f'flag = {flag}')
```

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `crypto/Baby-LCG/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/crypto/Baby-LCG/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
