# ASIS Cyber Security Contest Finals 2014: Satellite

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2626FCA8F1966216`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/satellite/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/satellite/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

On connecting to the server, we get the following message: When we sent Sattelite (sic), the server responded with a SAT formula, such as: That’s easy! Or at least it’s easy when you know logic and SAT. There are many SAT solvers, so just picking one of them and feeding them the formula should work. We chose picosat, because it has Python bindings through pycosat. After transforming the input format into a format that picosat can read, we got a valid solution. On IRC we found out the format of the solution should be 11001 for the result x1 ∧ x2 ∧ ¬x3 ∧ ¬x4 ∧ x5. That’s also easy to transform, given the solution. The only problem left is that sometimes, not all variables are used in the claus

## Concept

On connecting to the server, we get the following message: When we sent Sattelite (sic), the server responded with a SAT formula, such as: That’s easy! Or at least it’s easy when you know logic and SAT. There are many SAT solvers, so just picking one of them and feeding them the formula should work. We chose picosat, because it has Python bindings through pycosat. After transforming the input format into a format that picosat can read, we got a valid solution. On IRC we found out the format of the solution should be 11001 for the result x1 ∧ x2 ∧ ¬x3 ∧ ¬x4 ∧ x5. That’s also easy to transform, given the solution. The only problem left is that sometimes, not all variables are used in the claus

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: Satellite and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

netcat, python

## Phases

### analysis: Write-up

On connecting to the server, we get the following message: When we sent Sattelite (sic), the server responded with a SAT formula, such as: That’s easy! Or at least it’s easy when you know logic and SAT. There are many SAT solvers, so just picking one of them and feeding them the formula should work. We chose picosat, because it has Python bindings through pycosat. After transforming the input format into a format that picosat can read, we got a valid solution. On IRC we found out the format of t

**Expected:** hi all,  You must send a string for each level that would make the literal True
send "Sattelite"
...
(x4 ∨ x5) ∧ (¬x3 ∨ ¬x1) ∧ (¬x3 ∨ x5) ∧ (x3 ∨ ¬x4) ∧ (x1 ∨ ¬x5)

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/satellite/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/satellite/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
