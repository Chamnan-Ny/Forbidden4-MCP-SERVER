# Oh, a Camel!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9527B64F505B5F03`
> Repository: ImaginaryCTF/ImaginaryCTF-2024-Challenges
> Original path: Reversing/oh_a_camel/README.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Reversing/oh_a_camel/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2024 Challenges
**Difficulty:** 

## Description

While exploring twisted corridors of an ancient pyramid, you find a weird scroll with a camel drawn on it. You pick it up, but don't have too much time to inspect it...

## Concept

While exploring twisted corridors of an ancient pyramid, you find a weird scroll with a camel drawn on it. You pick it up, but don't have too much time to inspect it...

## Objective

Reproduce the documented solution for Oh, a Camel! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Don't reverse the whole thing, realize that the most important part is camlDuneexeMainis_position_legal_84 which checks whether given tile is a wall or not. Dump the whole maze (either by reading the values from the buffer or by using dynamic instrumentation to repeatedly call the function with different coordinates as arguments) and run DFS or BFS to solve it. Send the path to program's stdin and read the flag.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2024-Challenges`
- Path: `Reversing/oh_a_camel/README.md`
- Commit: `21ea0e040638b953f5cc0efca1d900024899a7bc`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Reversing/oh_a_camel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
