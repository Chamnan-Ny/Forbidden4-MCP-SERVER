# 11. Loom Of The Fates

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DF7DA1420195152A`
> Repository: Cryptonite-MIT/LabyrinthCTF-2026
> Original path: 11_Loom_Of_The_Fates/README.md
> Source: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/11_Loom_Of_The_Fates/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** LabyrinthCTF 2026
**Difficulty:** 

## Description

You descend the steps and are greeted by the Moirai. They welcome you to their floor. They require that you not proceed further. Can you untangle the weaves of the Fates themselves and complete your mission? Handout: Examples.yarn

## Concept

You descend the steps and are greeted by the Moirai. They welcome you to their floor. They require that you not proceed further. Can you untangle the weaves of the Fates themselves and complete your mission? Handout: Examples.yarn

## Objective

Reproduce the documented solution for 11. Loom Of The Fates and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

strings, file

## Phases

### exploitation: Solve

We have been given a mysterious file Examples.yarn. On reading the file, we see the following: There is also an instance available. On connecting to the instance, we can see the following: If we select option 2, we are greeted with the following: We can deduce that it is telling us the way in which the flag has been mangled and that it is sitting on top of the stack. If we choose option 1, we are shown the following prompt: If we enter any of the example programs provided to us, we can see their

Documented artifact:
## Hello World

"Hello World!" INSPECT

## Hello User

"Hello " DRAFT TIE INSPECT

## Reverse

DRAFT REVERSE INSPECT

## Palindrome

DRAFT DOUBLE REVERSE DYE INSPECT

## Print Input

DRAFT DRAFT CROSS INSPECT INSPECT

## Reverse Halves

DRAFT SEVER CROSS TIE INSPECT

## Secret Note

DRAFT "13" SHIFT INSPECT

**Expected:** SEVER "HADES" DYE CROSS REVERSE "-10" SHIFT CROSS TIE INSPECT

### exploitation: Solve (command 2)

We have been given a mysterious file Examples.yarn. On reading the file, we see the following: There is also an instance available. On connecting to the instance, we can see the following: If we select option 2, we are greeted with the following: We can deduce that it is telling us the way in which the flag has been mangled and that it is sitting on top of the stack. If we choose option 1, we are shown the following prompt: If we enter any of the example programs provided to us, we can see their

Documented artifact:
=== THE LOOM OF THE FATES ===
Welcome, mortal, to the weaving floor of the Moirai.
1. Practice at the Loom
2. Proceed forward
>

**Expected:** SEVER "HADES" DYE CROSS REVERSE "-10" SHIFT CROSS TIE INSPECT

### exploitation: Solve (command 3)

We have been given a mysterious file Examples.yarn. On reading the file, we see the following: There is also an instance available. On connecting to the instance, we can see the following: If we select option 2, we are greeted with the following: We can deduce that it is telling us the way in which the flag has been mangled and that it is sitting on top of the stack. If we choose option 1, we are shown the following prompt: If we enter any of the example programs provided to us, we can see their

Documented artifact:
The thread leading you forward has been meddled with.
The Moirai in an attempt to stall you have:
  1. severed the thread, splitting it in half
  2. shifted the pattern of the left half by 10
  3. reversed the flow of the left half
  4. dyed the right half with the key "HADES"
  5. tied the broken ends back together

The mangled thread is currently at the top of your stack.
Your journey forward will be blind. How will you untangle the thread?
>

**Expected:** SEVER "HADES" DYE CROSS REVERSE "-10" SHIFT CROSS TIE INSPECT

## Source

- Repository: `Cryptonite-MIT/LabyrinthCTF-2026`
- Path: `11_Loom_Of_The_Fates/README.md`
- Commit: `0eb9e29e23806224cfb92a1fe439726b29a17ce6`
- URL: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/11_Loom_Of_The_Fates/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
