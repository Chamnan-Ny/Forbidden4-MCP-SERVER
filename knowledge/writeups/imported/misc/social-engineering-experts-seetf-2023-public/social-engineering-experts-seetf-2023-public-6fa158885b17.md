# 1337er Word Search

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-96840C3A1553F29E`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/misc/1337er-word-search/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/misc/1337er-word-search/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

It's a bigger word search. Find the flag hidden in the grid, in any of the eight directions (horizontal, vertical, or diagonal).

## Concept

It's a bigger word search. Find the flag hidden in the grid, in any of the eight directions (horizontal, vertical, or diagonal).

## Objective

Reproduce the documented solution for 1337er Word Search and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

TBA -- you do some maths to determine that SEE{ only appears once in some specific position, but I need to double-check this. For now you can enter this in the console to see the flag:

```js
s = '';
for (let i = 0n; !s.endsWith('}'); i++)
	s += get(257n - i, 2n**1337n - 233n + i);
```

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/misc/1337er-word-search/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/misc/1337er-word-search/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
