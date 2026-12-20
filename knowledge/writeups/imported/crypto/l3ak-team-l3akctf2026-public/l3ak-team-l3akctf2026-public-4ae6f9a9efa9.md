# Software is a scam Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D0859A3DE46E1D56`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: hardware-rf/Software is a scam/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/hardware-rf/Software%20is%20a%20scam/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

If you understand circuits, this challenge shouldn't be that hard. It should mostly be tedious. The circuit diagram is actually 3 seperate circuits. I will solve them here individually. They all are required for the password to be right, but none of the input characters in these three blocks effect any of the input characters in any other block. For circuit one, we have four input characters labeled 1-4. If we look closely, there are 5 subcircuits that all need to be true for the password to autheticate. Those circuits can be written like so: The series of circuits in the first section only lead to a single possibility for characters 1-4. Flag part one: L3AK???????????????? For the 2nd large

## Concept

If you understand circuits, this challenge shouldn't be that hard. It should mostly be tedious. The circuit diagram is actually 3 seperate circuits. I will solve them here individually. They all are required for the password to be right, but none of the input characters in these three blocks effect any of the input characters in any other block. For circuit one, we have four input characters labeled 1-4. If we look closely, there are 5 subcircuits that all need to be true for the password to autheticate. Those circuits can be written like so: The series of circuits in the first section only lead to a single possibility for characters 1-4. Flag part one: L3AK???????????????? For the 2nd large

## Objective

Reproduce the documented solution for Software is a scam Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Author: JAGIC
- Author: JAGIC (command 2)

## Phases

### analysis: Author: JAGIC

If you understand circuits, this challenge shouldn't be that hard. It should mostly be tedious. The circuit diagram is actually 3 seperate circuits. I will solve them here individually. They all are required for the password to be right, but none of the input characters in these three blocks effect any of the input characters in any other block. For circuit one, we have four input characters labeled 1-4. If we look closely, there are 5 subcircuits that all need to be true for the password to aut

Documented artifact:
((C1 x C4) + C1) xnor C2 == 5c
(C1 & C3) nor (C2 xor C4) == 87
C3 xor C4 == 0a
C2 - C1 == e7
C3 - C1 == f4

**Expected:** gives us a single possible combination of C5, C10, C15, and C20.

### analysis: Author: JAGIC (command 2)

If you understand circuits, this challenge shouldn't be that hard. It should mostly be tedious. The circuit diagram is actually 3 seperate circuits. I will solve them here individually. They all are required for the password to be right, but none of the input characters in these three blocks effect any of the input characters in any other block. For circuit one, we have four input characters labeled 1-4. If we look closely, there are 5 subcircuits that all need to be true for the password to aut

Documented artifact:
C5 - C20 == fe
(C10 & C20) xor !(C5) == d9
(C5 & C10) & (C15 xnor C20) == 59
d6 > (C15 + C10)
bd < (C15 + C10)

**Expected:** gives us a single possible combination of C5, C10, C15, and C20.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `hardware-rf/Software is a scam/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/hardware-rf/Software%20is%20a%20scam/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
