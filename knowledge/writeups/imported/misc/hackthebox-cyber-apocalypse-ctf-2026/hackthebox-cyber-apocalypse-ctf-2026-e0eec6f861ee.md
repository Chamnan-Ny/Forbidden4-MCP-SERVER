# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F903AE4793C9F79`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: coding/Ash Record/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/coding/Ash%20Record/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Ash Record ​ 9th July 2026 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Medium

## Concept

Ash Record ​ 9th July 2026 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Medium

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Sorting
- Dynamic programming with a small, bounded state space
- Careful iteration order to avoid a single residue completing two steps at once

## Tools

python, strings

## Phases

### analysis: Step 1: Sort residues by timestamp

A match must walk the extraction sequence strictly forward in time, but the residues are recovered in arbitrary order. Sorting them first means the matching process can simply scan left to right.

```python
samples.sort()
```

### analysis: Step 2: Define the state

Let dp[j] be the earliest timestamp at which the first j steps of the extraction sequence have been confirmed by some valid subsequence seen so far. dp[0] starts as "negative infinity" (zero steps confirmed, no prior timestamp to respect a gap against), and every other dp[j] starts as infinity (not yet reachable). Keeping the *earliest* possible completion time for each prefix length — rather than just "reachable or not" — matters because an earlier completion time leaves more room for the remai

```python
dp = [INF] * (P + 1)
dp[0] = -INF
```

### analysis: Step 3: Try to extend a match with each residue

For a residue with type typ, it can only extend a match ending at sequence position j-1 if typ equals pattern[j-1]. If it can, the extension is valid only when the gap since the previous matched residue is large enough.

```python
if typ == pattern[j-1] and dp[j-1] != INF:
    if dp[j-1] == -INF or ts - dp[j-1] >= min_gap:
        if ts < dp[j]:
            dp[j] = ts
```

### analysis: Step 4: Process sequence positions from the back

Within one residue's turn, positions must be updated from j = P down to j = 1, not the other way round. Updating forwards would let a single residue extend dp[j-1] first and then immediately read that fresh value to extend dp[j] in the same step — effectively matching one residue to two consecutive sequence positions at once, which isn't a valid subsequence.

```python
for j in range(P, 0, -1):
    ...
```

### analysis: Step 5: Read off the answer

After every residue has been processed, the answer is the largest j for which dp[j] is still finite — the longest prefix that was ever confirmed.

```python
for j in range(P, -1, -1):
    if dp[j] < INF:
        answer = j
        break
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `coding/Ash Record/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/coding/Ash%20Record/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
