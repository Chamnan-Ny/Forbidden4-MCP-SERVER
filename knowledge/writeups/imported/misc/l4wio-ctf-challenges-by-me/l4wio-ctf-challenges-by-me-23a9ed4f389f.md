# pokedex

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D154B23E72E33FED`
> Repository: l4wio/CTF-challenges-by-me
> Original path: svattt-2015/final/pokedex/README.md
> Source: https://github.com/l4wio/CTF-challenges-by-me/blob/9513ec38a93b785b3ba765aff3d9b18023e83b1d/svattt-2015/final/pokedex/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Svattt 2015
**Difficulty:** 

## Description

There is uninitliazed value, when add a pokémon. https://github.com/l4wio/CTF-challenges-by-me/blob/master/svattt-2015/final/pokedex/server.c#L176-L177 So, to trigger and leverage the bug, we add a valid one first, when be asking: https://github.com/l4wio/CTF-challenges-by-me/blob/master/svattt-2015/final/pokedex/server.c#L206 We say Yes, then on the second one, we make an invalid size to trigger. From now on, we can easily overflow on data heap (because it's re-using buffer data of the previous pokémon - the first time we adding pokémon). Then simply, overwrite the path of pokémon ascii to read the flag.

## Concept

There is uninitliazed value, when add a pokémon. https://github.com/l4wio/CTF-challenges-by-me/blob/master/svattt-2015/final/pokedex/server.c#L176-L177 So, to trigger and leverage the bug, we add a valid one first, when be asking: https://github.com/l4wio/CTF-challenges-by-me/blob/master/svattt-2015/final/pokedex/server.c#L206 We say Yes, then on the second one, we make an invalid size to trigger. From now on, we can easily overflow on data heap (because it's re-using buffer data of the previous pokémon - the first time we adding pokémon). Then simply, overwrite the path of pokémon ascii to read the flag.

## Objective

Reproduce the documented solution for pokedex and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

https://github.com/l4wio/CTF-challenges-by-me/blob/master/svattt-2015/final/pokedex/solution.py

## Source

- Repository: `l4wio/CTF-challenges-by-me`
- Path: `svattt-2015/final/pokedex/README.md`
- Commit: `9513ec38a93b785b3ba765aff3d9b18023e83b1d`
- URL: https://github.com/l4wio/CTF-challenges-by-me/blob/9513ec38a93b785b3ba765aff3d9b18023e83b1d/svattt-2015/final/pokedex/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
