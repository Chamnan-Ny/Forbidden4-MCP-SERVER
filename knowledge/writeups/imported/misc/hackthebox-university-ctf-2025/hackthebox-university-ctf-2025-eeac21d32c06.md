# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0B6295B91F8ED4E7`
> Repository: hackthebox/university-ctf-2025
> Original path: coding/Cellcode/README.md
> Source: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/coding/Cellcode/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** University CTF 2025
**Difficulty:** 

## Description

Cellcode 2nd October 2025 Prepared By: 6cloudguy Challenge Author: 6cloudguy Difficulty: Medium

## Concept

Cellcode 2nd October 2025 Prepared By: 6cloudguy Challenge Author: 6cloudguy Difficulty: Medium

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Logic simulation
- Working with 2D arrays
- Parsing strings and rules
- Problem decomposition

## Tools

python, strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Felix Brambletail’s enchanted petri dish is supposed to be a harmless cocoa-side hobby—until its living sugar-cells start blinking in the exact rhythm of the Starshard Bauble.
When the Bauble vanishes, the dish “rewinds” too, as if someone scrubbed a corrupted wish from reality.
Help Felix replay the experiment faithfully and see what pattern survives the rollback.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Felix Brambletail — Tinselwick’s Hot Cocoa Coder — doesn’t just stir marshmallows. Between Everlight rehearsals, he runs tiny “life spells” on enchanted petri dishes, where living sugar-cells blink like little lanterns. This year, Felix and Tilda Baublenose noticed something eerie: the dish’s living patterns were syncing with the Starshard Bauble’s flicker logs. And at the exact moment the Bauble vanished, both records seemed to rewind — as if a corrupted line of festive magic had been rejected and rolled back. Felix needs a simulator he can trust: a precise way to evolve the dish forward in time, one generation at a time, following a spell-rule that controls when dead cells awaken and when living cells endure. Your task is to simulate the dish for T generations. Each generation updates all cells in parallel based on the number of alive neighbors (up to 8 surrounding cells inside the grid), using the provided rulestring.

Input format:
- The first line is an integer N, the size of the grid (N x N) representing Felix's petri dish.
- The next N lines each contain N characters (0 or 1) representing the initial state of the dish.
    - 0 = dead cell, 1 = alive cell
- The next line is a

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
N = int(input())  
grid = [list(input().strip()) for _ in range(N)]  
rule = input()  
generations = int(input())
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
birth, survive = rule.split('/')
birth_nums = set(int(x) for x in birth[1:])
survive_nums = set(int(x) for x in survive[1:])
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
grid = [[int(cell) for cell in row] for row in grid]
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
for _ in range(generations):
new_grid = [[0] * m for _ in range(n)]
...
grid = new_grid
```

## Source

- Repository: `hackthebox/university-ctf-2025`
- Path: `coding/Cellcode/README.md`
- Commit: `9b92e41b064dcb366cb530282f6cd6bcb5e95522`
- URL: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/coding/Cellcode/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
