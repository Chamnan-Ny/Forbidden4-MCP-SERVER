# The Amazing Race

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EA441C25CEF9B624`
> Repository: ImaginaryCTF/ImaginaryCTF-2024-Challenges
> Original path: Web/the_amazing_race/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Web/the_amazing_race/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2024 Challenges
**Difficulty:** 

## Description

I've hidden my flag in an impenetrable maze! Try as you might, even though it's right there, you'll never get the flag!

## Concept

I've hidden my flag in an impenetrable maze! Try as you might, even though it's right there, you'll never get the flag!

## Objective

Reproduce the documented solution for The Amazing Race and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

There is a race condition where the server first checks if the player can move, then moves the player, then updates whether or not the player can move. This means that by submitting many simultaneous requests to move the same direction at the same time, you can move multiple spaces in a direction that you would normally only be able to move space in, allowing you to tunnel through walls. See x.py for a partial solution.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2024-Challenges`
- Path: `Web/the_amazing_race/README.md`
- Commit: `21ea0e040638b953f5cc0efca1d900024899a7bc`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Web/the_amazing_race/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
