# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8911B31DE025E5C`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: coding/Granary Seal/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/coding/Granary%20Seal/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Granary Seal ​ 9th July 2026 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Very Easy

## Concept

Granary Seal ​ 9th July 2026 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Very Easy

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic I/O parsing
- Using hash sets for O(1) membership testing
- Looping and counting

## Tools

python

## Phases

### analysis: Step 2: Parse the three custody rolls

Read each roll's size, then that many names into its own set.

```python
C = int(input())
clerks = {input() for _ in range(C)}

CS = int(input())
countersigners = {input() for _ in range(CS)}

R = int(input())
couriers = {input() for _ in range(R)}
```

### analysis: Step 3: Parse and check each order

Each order line holds exactly three space-separated names, in clerk / countersigner / courier order. An order survives only if every one of the three hands is present in its matching set.

```python
N = int(input())
valid = 0
for _ in range(N):
    c, cs, co = input().split()
    if c in clerks and cs in countersigners and co in couriers:
        valid += 1
```

### analysis: Step 5: Fast I/O for larger inputs

The largest hidden test cases have up to 5000 orders and rolls of 20 names each — trivial for input() in Python, but per-line reads still carry overhead that adds up. Since names never contain whitespace, the entire input can be treated as one flat stream of tokens instead of a sequence of lines: An index cursor is then advanced manually as each value is consumed — one call to read a count, and one to pull that many names into a set — replacing the input() calls from Steps 2 and 3 with lookups i

```python
data = sys.stdin.buffer.read().split()
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `coding/Granary Seal/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/coding/Granary%20Seal/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
