# Hardware is a scam Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCFB329DBFE1D44C`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: hardware-rf/Hardware is a scam/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/hardware-rf/Hardware%20is%20a%20scam/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

If you understand circuits, this challenge should make sense, but the solve path still may seem unclear. The key idea behind this challenge was to simplify the circuit. There are a lot of sections throughout the circuit that can be simplified to much shorter logic gates, and thus brute forcers will be much faster / not necessary. First, let's look at the top block. There are a lot of logic gates on inputs C1-C4. Let's first see how many possible solutions C1-C4 have with just these logic gates. We see that there are 5 circuits that all need to be correct for this circuit block to respond true. These logic gates are below: We find that there exit only 2 possible combinations of C1-C4 that sat

## Concept

If you understand circuits, this challenge should make sense, but the solve path still may seem unclear. The key idea behind this challenge was to simplify the circuit. There are a lot of sections throughout the circuit that can be simplified to much shorter logic gates, and thus brute forcers will be much faster / not necessary. First, let's look at the top block. There are a lot of logic gates on inputs C1-C4. Let's first see how many possible solutions C1-C4 have with just these logic gates. We see that there are 5 circuits that all need to be correct for this circuit block to respond true. These logic gates are below: We find that there exit only 2 possible combinations of C1-C4 that sat

## Objective

Reproduce the documented solution for Hardware is a scam Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Author: JAGIC
- Author: JAGIC (command 2)
- Author: JAGIC (command 3)

## Tools

python

## Phases

### analysis: Author: JAGIC

If you understand circuits, this challenge should make sense, but the solve path still may seem unclear. The key idea behind this challenge was to simplify the circuit. There are a lot of sections throughout the circuit that can be simplified to much shorter logic gates, and thus brute forcers will be much faster / not necessary. First, let's look at the top block. There are a lot of logic gates on inputs C1-C4. Let's first see how many possible solutions C1-C4 have with just these logic gates.

Documented artifact:
((C1 * C4) + C1) xnor C2 == 5c
(C1 & C3) nor (C2 xor C4) == 87
C3 xor C4 == 0a
(C2 xor C1) xor C3 == 3e
C3 - C1 == 4f

**Expected:** We see that there are 5 circuits that all need to be correct for this circuit block to respond true.

### analysis: Author: JAGIC (command 2)

If you understand circuits, this challenge should make sense, but the solve path still may seem unclear. The key idea behind this challenge was to simplify the circuit. There are a lot of sections throughout the circuit that can be simplified to much shorter logic gates, and thus brute forcers will be much faster / not necessary. First, let's look at the top block. There are a lot of logic gates on inputs C1-C4. Let's first see how many possible solutions C1-C4 have with just these logic gates.

Documented artifact:
(C5 xor C34) == 0x06

(C6 - (
    (C1 >> 5)
    *
    (((C15 | C24) / (C24 | C15))
    | (((C21 nand C30) / (C30 nand C21)) > 5)
    *
    (((C21 nor C30) / (C30 nor C21))
    | (((C14 xnor C23) / (C23 xnor C14)) > 5)
    *
    (((((C27 xor C9) | C18) / (C18 | (C9 xor C27)))
    | ((((C19 & C28) | C10) / (C10 | (C28 & C19))) > 5)
    *
    (((((C32 | C14) / (C14 | C32)) > 5)
    *
    (((((C29 xnor C11) / (C11 xnor C29)) > 5)
    *
    ((((((C33 + C15) | C24) / (C24 | (C15 + C33)))
    | (((C12 | C21) / (C21 | C12)) > 5)
    *
    ((((((C29 xnor C10) / (C10 xnor C29)) << 1)
    | ((((C21 xor C30) | C11) / (C11 |

**Expected:** We see that there are 5 circuits that all need to be correct for this circuit block to respond true.

### analysis: Author: JAGIC (command 3)

If you understand circuits, this challenge should make sense, but the solve path still may seem unclear. The key idea behind this challenge was to simplify the circuit. There are a lot of sections throughout the circuit that can be simplified to much shorter logic gates, and thus brute forcers will be much faster / not necessary. First, let's look at the top block. There are a lot of logic gates on inputs C1-C4. Let's first see how many possible solutions C1-C4 have with just these logic gates.

Documented artifact:
(C5 xor C34) == 0x06
(C6 - ((C1 >> 5) * (1 | (1 > 5) * (1 | (1 > 5) * ((1 | (1 > 5) * (((1 > 5) * (((1 > 5) * (((1 | (1 > 5) * ((((1 > 5) * (1 | (1 > 5) * (1 > 5) * ((1 | (1 > 5) * (1 | (1 > 5) * ((1 | (1 > 5) * (1 | (1 > 5) * (((1 | (1 > 5) * (((1 > 5) * ((1 > 5) * ((1 > 5) * ((1 | (1 > 5) * (((1 | (1 > 5) * (((1 > 5) * (1 << 4)))

**Expected:** We see that there are 5 circuits that all need to be correct for this circuit block to respond true.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `hardware-rf/Hardware is a scam/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/hardware-rf/Hardware%20is%20a%20scam/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
