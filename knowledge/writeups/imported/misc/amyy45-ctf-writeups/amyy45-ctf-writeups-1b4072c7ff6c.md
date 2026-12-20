# fantasy ctf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46726CE9780F9834`
> Repository: amyy45/CTF-Writeups
> Original path: Misc/fantasy-ctf.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/Misc/fantasy-ctf.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Challenge Name: FANTASY CTF Category: Misc / Intro Difficulty: Easy Platform: picoCTF Author: syreal Date: *04-12-25*

## Concept

Challenge Name: FANTASY CTF Category: Misc / Intro Difficulty: Easy Platform: picoCTF Author: syreal Date: *04-12-25*

## Objective

Reproduce the documented solution for fantasy ctf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Play through the interactive story
- 3. Completing the “sanity” challenge

## Tools

netcat

## Phases

### analysis: 2. Play through the interactive story

The terminal displays a narrative where you must press Enter repeatedly to continue. Important decision points: Choosing account type

**Expected:** [A] Register multiple accounts
[B] Share an account
[C] Register a single private account  ← Correct
...
[A] Play the game  ← Correct
[B] Search the Ether for the flag (not allowed)

### analysis: 3. Completing the “sanity” challenge

The in-game bar loads to 100%:

Documented artifact:
Playing the Game: 100%
Playing the Game completed successfully!

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `Misc/fantasy-ctf.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/Misc/fantasy-ctf.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
