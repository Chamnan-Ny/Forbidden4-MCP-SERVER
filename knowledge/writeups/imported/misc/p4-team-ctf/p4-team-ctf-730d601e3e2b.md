# Programming02, PPC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DD1224B1F8A9DC75`
> Repository: p4-team/ctf
> Original path: 2020-01-04-whitehat/programming02/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-01-04-whitehat/programming02/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 2020 01 04 Whitehat
**Difficulty:** 

## Description

Public 2020 01 04 whitehat write-up for Programming02, PPC.

## Concept

Public 2020 01 04 whitehat write-up for Programming02, PPC.

## Objective

Reproduce the documented solution for Programming02, PPC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
123
456
789
*0#

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
f(_, 1) = 1
f(1, n) = f(6, n-1) + f(8, n-1)
f(2, n) = f(7, n-1) + f(9, n-1)
f(3, n) = f(4, n-1) + f(8, n-1)
f(4, n) = f(3, n-1) + f(9, n-1) + f(0, n-1)
...

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
ABA
CDC
CDC
ABA

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
A -> [C, D]
B -> [C, C]
C -> [A, C, B]
D -> [A, A]

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** R = Integers(10**39)
mat = Matrix(R, [
    [0, 0, 1, 2],
    [0, 0, 1, 0],
    [1, 2, 1, 0],
    [1, 0, 0, 0],
])

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
start = vector(R, [2, 0, 0, 1])

## Source

- Repository: `p4-team/ctf`
- Path: `2020-01-04-whitehat/programming02/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-01-04-whitehat/programming02/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
