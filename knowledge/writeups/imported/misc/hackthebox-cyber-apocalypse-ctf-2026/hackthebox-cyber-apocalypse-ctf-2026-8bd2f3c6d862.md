# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-862009C9C6F6B35B`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: coding/Toll Schedule/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/coding/Toll%20Schedule/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Toll Schedule ​ 9th July 2026 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Easy

## Concept

Toll Schedule ​ 9th July 2026 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Easy

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Sorting
- Greedy algorithm design and correctness reasoning (exchange argument)
- Binary search over a sorted collection

## Tools

python

## Phases

### analysis: Step 2: Sort both lists

Sorting the clearances lets a binary search locate "the smallest clearance opening at or after X" in place of a linear scan.

```python
arrivals.sort()
windows.sort()
```

### analysis: Step 3: Find the earliest qualifying clearance for each convoy

For each arrival, in increasing order, bisect_left finds the position of the smallest remaining clearance opening time that is >= the arrival. Because available stays sorted, this locates the correct clearance in O(log G) instead of scanning every remaining clearance.

```python
i = bisect.bisect_left(available, a)
```

### analysis: Step 4: Assign it and remove it from the pool

Once found, that clearance is no longer available to later convoys. Its wait contributes to the running total.

```python
total += available[i] - a
available.pop(i)
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `coding/Toll Schedule/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/coding/Toll%20Schedule/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
