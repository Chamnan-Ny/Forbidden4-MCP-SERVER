# Crazy Circuit Conundrum

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DC25E475FA41500B`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/midnightsun-ctf-2018-finals/crazy-circuit-conundrum/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/midnightsun-ctf-2018-finals/crazy-circuit-conundrum/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2018
**Difficulty:** 

## Description

Public 2018 write-up for Crazy Circuit Conundrum.

## Concept

Public 2018 write-up for Crazy Circuit Conundrum.

## Objective

Reproduce the documented solution for Crazy Circuit Conundrum and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** We are trying to break into their safe storage. We have exposed the panel of the lock mechanism and revealed a circuit. Go to the organizers table and see if you can unlock the entry to the storage.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
5   =   AND(1,2,3,4,6,7,8,9)
1   =   28
28  =   AND(26, 27)
26  =   74
78  =   NOT(73)
73  =   A
27  =   B
2   =   31
31  =   AND(29,30)
29  =   95
95  =   NOT(94)
94  =   M
30  =   G
3   =   24
24  =   AND(22,23)
22  =   E
23  =   O
4   =   21
21  =   AND(19,20)
20  =   K
19  =   90
90  =   NOT(89)
89  =   H
6   =   34
34  =   AND(32, 33)
32  =   74
74  =   NOT(73)
73  =   A
33  =   78
78  =   NOT(77)
77  =   C
7   =   35
35  =   AND(133,134)
133 =   33
134 =   42
8   =   43
43  =   AND(41,42)
41  =   86
86  =   NOT(85)
85  =   D
42  =   105
105 =   NOT(104)
104 =   P
9   =   40
40  =   AND(38,39)
38  =   F
39  =   41

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
And(Not(A),
    B,
    Not(M),
    G,
    E,
    O,
    Not(H),
    K,
    Not(C),
    Not(P),
    Not(D),
    F)
A = 1
B = 0
C = 1
D = 1
E = 0
F = 0
G = 0
H = 1
I = ?
J = ?
K = 0
L = ?
M = 1
N = ?
O = 0
P = 1
10110001??0?1?01

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/midnightsun-ctf-2018-finals/crazy-circuit-conundrum/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/midnightsun-ctf-2018-finals/crazy-circuit-conundrum/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
