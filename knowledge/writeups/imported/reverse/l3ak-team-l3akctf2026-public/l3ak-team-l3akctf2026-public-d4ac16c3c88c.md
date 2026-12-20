# Subleq Scramble Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-313FCED4312B232B`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: rev/subleq-scramble/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/subleq-scramble/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

data.subleq is a memdump of a 16-bit Subleq program that had simulated Langton's Ant (a reversible Cellular Automaton) on an 84 by 38 binary grid of cells for exactly 9999 ticks. The program can actually be rerun and continued from this point forward, as it refreshes the 9999 tick countdown when it's run from instruction 0. Using dynamic analysis and you should be able to pinpoint every access to the binary data at the end of the program, which follows a pattern where it always flips a bit then accesses the next one +-1 or +-84 ints away. One can then visualize this grid and notice the exact pattern following Langton's Ant rules. With one ant, these rules are actually fully reversible. You c

## Concept

data.subleq is a memdump of a 16-bit Subleq program that had simulated Langton's Ant (a reversible Cellular Automaton) on an 84 by 38 binary grid of cells for exactly 9999 ticks. The program can actually be rerun and continued from this point forward, as it refreshes the 9999 tick countdown when it's run from instruction 0. Using dynamic analysis and you should be able to pinpoint every access to the binary data at the end of the program, which follows a pattern where it always flips a bit then accesses the next one +-1 or +-84 ints away. One can then visualize this grid and notice the exact pattern following Langton's Ant rules. With one ant, these rules are actually fully reversible. You c

## Objective

Reproduce the documented solution for Subleq Scramble Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . []. . . [][]. . . []. . []. []. . [][]. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . []. . . . . []. []. []. []. []. . []. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . []. . . . []. . [][][]. [][]. . []. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . []. . . . . []. []. []. []. []. . []. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . [][][]. []

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `rev/subleq-scramble/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/subleq-scramble/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
