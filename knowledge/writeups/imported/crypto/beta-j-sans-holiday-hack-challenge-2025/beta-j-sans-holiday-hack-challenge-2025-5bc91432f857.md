# TASK 16 - Quantgnome Leap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B3182E9C896AA2B9`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2025
> Original path: ACT 2/ACT2 - TASK17 - Going in Reverse.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%202/ACT2%20-%20TASK17%20-%20Going%20in%20Reverse.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** SANS Holiday Hack Challenge 2025
**Difficulty:** 

## Description

Kevin in the Retro Store needs help rewinding tech and going in reverse. Extract the flag and enter it here.

## Concept

Kevin in the Retro Store needs help rewinding tech and going in reverse. Extract the flag and enter it here.

## Objective

Kevin in the Retro Store needs help rewinding tech and going in reverse. Extract the flag and enter it here.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)

## Tools

strings, cyberchef

## Phases

### analysis: PROCEDURE :

Kevin gives us a 5.25" floppy containg a BASIC program - oh.....this really brings back soem fond memories!! Luckily BASIC is a pretty straightforward language to understand. The program declares two variables at the start ENC_PASS$ and ENC_FLAG and these seem to both contain encrypted (or encoded) strings. The program then asks the user to enter a password and checks whether it is the same length as ENC_PASS$ - so we know that the password it is expecting is 8 characters long. Next the program

Documented artifact:
[
  { "op": "XOR",
    "args": [{ "option": "Decimal", "string": "7" }, "Standard", false] }
]

**Expected:** gives us a 5.

### analysis: PROCEDURE : (command 2)

Kevin gives us a 5.25" floppy containg a BASIC program - oh.....this really brings back soem fond memories!! Luckily BASIC is a pretty straightforward language to understand. The program declares two variables at the start ENC_PASS$ and ENC_FLAG and these seem to both contain encrypted (or encoded) strings. The program then asks the user to enter a password and checks whether it is the same length as ENC_PASS$ - so we know that the password it is expecting is 8 characters long. Next the program

Documented artifact:
30 ENC_FLAG$ = "DSA|auhts*wkfi=dhjwubtthut+dhhkfis+hnkz" ' old "DSA|qnisf`bX_huXariz"

**Expected:** gives us a 5.

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2025`
- Path: `ACT 2/ACT2 - TASK17 - Going in Reverse.md`
- Commit: `ae52c4eae2f1b890bdcd4006494744d391f3b5fe`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%202/ACT2%20-%20TASK17%20-%20Going%20in%20Reverse.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
