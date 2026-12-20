# Break Out The Cage

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-381589E54B0F77BA`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Break Out The Cage.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Break%20Out%20The%20Cage.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for Break Out The Cage.

## Concept

Reproduce the documented solution for Break Out The Cage and recover the flag.

## Objective

Reproduce the documented solution for Break Out The Cage and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** [vigener-solver](https://www.guballa.de/vigenere-solver)

> Dads Tasks - The RAGE...THE CAGE... THE MAN... THE LEGEND!!!!
One. Revamp the website
Two. Put more quotes in script
Three. Buy bee pesticide
Four. Help him with acting lessons
Five. Teach Dad what "information security" is.
In case I forget.... Mydadisghostrideraintthatcoolnocausehesonfirejokes

### ssh

==weston:Mydadisghostrideraintthatcoolnocausehesonfirejokes==  (weston found in source code also question)

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
> Broadcast message from weston@national-treasure (pts/0) (Sat Aug 13 16:52:24 20                                                                               
AHHHHHHH THEEEEE BEEEEESSSS!!!!!!!! (through wall)

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** `/opt/.dads_scripts/spread_the_quotes.py`
`/opt/.dads_scripts/.files/.quotes`

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```text
> #!/usr/bin/env python
#Copyright Weston 2k20 (Dad couldnt write this with all the time in the world!)
import os
import random
lines = open("/opt/.dads_scripts/.files/.quotes").read().splitlines()
quote = random.choice(lines)
os.system("wall " + quote)
```

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Break Out The Cage.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Break%20Out%20The%20Cage.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
