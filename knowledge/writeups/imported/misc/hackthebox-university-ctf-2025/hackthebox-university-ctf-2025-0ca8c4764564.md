# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5B52EEF86F6CDB9E`
> Repository: hackthebox/university-ctf-2025
> Original path: coding/Flickering Snowglobe/README.md
> Source: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/coding/Flickering%20Snowglobe/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** University CTF 2025
**Difficulty:** 

## Description

Flickering Snowglobe ​ 18th December 2025 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Very Easy

## Concept

Flickering Snowglobe ​ 18th December 2025 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Very Easy

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic input parsing
- Looping over a string
- Comparing adjacent characters
- Handling large input efficiently (O(N))

## Tools

python, strings

## Phases

### analysis: Solving the challenge

To begin, we will parse our given input. The first line contains the length of the pulse string S, while the second line contains the pulse string itself. Now, we can initialize the segment counter. We initialize with the value 1, because there is always at least one segment, since empty strings are not allowed. Finally, we can count the transitions between adjacent pulses. We will iterate from i = 0, to i = N - 2 so S[i + 1] is always valid. If the current pulse differs from the next pulse, a s

```python
N = int(input())
S = input()
```

### analysis: Solving the challenge (command 2)

To begin, we will parse our given input. The first line contains the length of the pulse string S, while the second line contains the pulse string itself. Now, we can initialize the segment counter. We initialize with the value 1, because there is always at least one segment, since empty strings are not allowed. Finally, we can count the transitions between adjacent pulses. We will iterate from i = 0, to i = N - 2 so S[i + 1] is always valid. If the current pulse differs from the next pulse, a s

```python
cnt = 1
```

### analysis: Solving the challenge (command 3)

To begin, we will parse our given input. The first line contains the length of the pulse string S, while the second line contains the pulse string itself. Now, we can initialize the segment counter. We initialize with the value 1, because there is always at least one segment, since empty strings are not allowed. Finally, we can count the transitions between adjacent pulses. We will iterate from i = 0, to i = N - 2 so S[i + 1] is always valid. If the current pulse differs from the next pulse, a s

```python
for i in range(N - 1):
    if S[i] != S[i+1]: cnt += 1
```

## Source

- Repository: `hackthebox/university-ctf-2025`
- Path: `coding/Flickering Snowglobe/README.md`
- Commit: `9b92e41b064dcb366cb530282f6cd6bcb5e95522`
- URL: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/coding/Flickering%20Snowglobe/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
