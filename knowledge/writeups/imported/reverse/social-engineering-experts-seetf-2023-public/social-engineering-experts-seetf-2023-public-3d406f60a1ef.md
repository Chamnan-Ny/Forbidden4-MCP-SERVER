# Cubeland

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-03C732A01EE6AFD9`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/re/cubeland/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/re/cubeland/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

1. Reverse the strings to know where the player coordinates are 2. Reverse the functions that display the screen + fill the pixel buffer to know that there is a function that computes the colours per-pixel 3. Reverse the first few lines of the function to know which variables reference the player's position 4. Notice that there is a loop over an array of 21 numbers, and that loop won't be executed unless the player's position is within a bounding box 5. Substitute the coordinates of the bounding box into the player's coordinates to render the flag.

## Concept

1. Reverse the strings to know where the player coordinates are 2. Reverse the functions that display the screen + fill the pixel buffer to know that there is a function that computes the colours per-pixel 3. Reverse the first few lines of the function to know which variables reference the player's position 4. Notice that there is a loop over an array of 21 numbers, and that loop won't be executed unless the player's position is within a bounding box 5. Substitute the coordinates of the bounding box into the player's coordinates to render the flag.

## Objective

Reproduce the documented solution for Cubeland and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings

## Phases

### exploitation: Solution

1. Reverse the strings to know where the player coordinates are 2. Reverse the functions that display the screen + fill the pixel buffer to know that there is a function that computes the colours per-pixel 3. Reverse the first few lines of the function to know which variables reference the player's position 4. Notice that there is a loop over an array of 21 numbers, and that loop won't be executed unless the player's position is within a bounding box 5. Substitute the coordinates of the bounding

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/re/cubeland/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/re/cubeland/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
