# smart calculator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-811FA90F7BDCEA32`
> Repository: downunderctf/Challenges_2023_Public
> Original path: misc/smart-calculator/solve/WRITEUP.md
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/misc/smart-calculator/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

Smart Calculator ============ The aim is to ouptut the variable "flag" using eval. We control the input to eval, however, it must be a number due to the functions, "isNaN" and "Number". Within the "Calculator" function, there is the ability to write to the global object to any arbitrary key. By writing to the keys "isNaN" and "Number", the functions are overwritten. When executing the "To Decimal" function in this state, the functions will throw errors, but "eval" still executes with your input due to the try catch. Inputs to solve challenge: Shorter solve:

## Concept

Smart Calculator ============ The aim is to ouptut the variable "flag" using eval. We control the input to eval, however, it must be a number due to the functions, "isNaN" and "Number". Within the "Calculator" function, there is the ability to write to the global object to any arbitrary key. By writing to the keys "isNaN" and "Number", the functions are overwritten. When executing the "To Decimal" function in this state, the functions will throw errors, but "eval" still executes with your input due to the try catch. Inputs to solve challenge: Shorter solve:

## Objective

Reproduce the documented solution for smart calculator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
1
isNaN
1
1
1
Number
1
1
1
2
flag

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
1
isNaN
x
x
x
2
flag

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `misc/smart-calculator/solve/WRITEUP.md`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/misc/smart-calculator/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
