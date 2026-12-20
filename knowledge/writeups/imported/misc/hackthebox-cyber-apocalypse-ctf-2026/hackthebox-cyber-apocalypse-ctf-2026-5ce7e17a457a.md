# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-63341EBAF0D8091D`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: coding/Three Tankards and a Lie/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/coding/Three%20Tankards%20and%20a%20Lie/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Three Tankards and a Lie ​ 9th July 2026 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Very Easy

## Concept

Three Tankards and a Lie ​ 9th July 2026 ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Very Easy

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic I/O parsing
- Array indexing and in-place swapping
- Building and using an inverse mapping

## Tools

python

## Phases

### analysis: Step 1: Model the bar as an array

Represent the tankards as an array board, where board[pos] holds the item currently sitting at position pos. Initially every tankard holds the item matching its own number, so board[i] = i.

```python
board = list(range(N + 1))
```

### analysis: Step 2: Apply every swap in order

A swap (a, b) exchanges whatever is currently at position a with whatever is currently at position b -- not the original items, whatever is physically sitting there *right now*. A plain array swap models this exactly, and applying all M swaps in sequence leaves board describing the bar's final state.

```python
for a, b in swaps:
    board[a], board[b] = board[b], board[a]
```

### analysis: Step 3: Build the inverse mapping

board[pos] answers "what item is at this position," but every query asks the opposite question: "where did this item end up." Since board is a permutation of 1..N, it can be inverted in a single linear pass: for each position, record that the item found there now lives at that position.

```python
final_pos_of = [0] * (N + 1)
for pos in range(1, N + 1):
    final_pos_of[board[pos]] = pos
```

### analysis: Step 4: Answer every query in O(1)

With the inverse built, each of the Q queries is a single array lookup -- no need to replay any swaps per query.

```python
for p in queries:
    print(final_pos_of[p])
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `coding/Three Tankards and a Lie/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/coding/Three%20Tankards%20and%20a%20Lie/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
