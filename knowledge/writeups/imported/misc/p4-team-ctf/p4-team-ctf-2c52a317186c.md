# zip (300, coding)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF2FF60D94CF8AA2`
> Repository: p4-team/ctf
> Original path: 2016-08-21-bioterra-ctf/zip/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-08-21-bioterra-ctf/zip/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 08 21 Bioterra CTF
**Difficulty:** 

## Description

Public 2016 08 21 bioterra ctf write-up for zip (300, coding).

## Concept

Public 2016 08 21 bioterra ctf write-up for zip (300, coding).

## Objective

Reproduce the documented solution for zip (300, coding) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
1 main(
2 ){int
3 n=24
4 ;whil
5 e(n--
6 ){put
7 char(
8 
9 
10 ]^n);
11 }}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
In [1]: s="FLAGB"

In [2]: for i, c in zip(range(23,0,-1), s):
   ...:     print chr(ord(c)^i)
   ...:     
Q
Z
T
S
Q

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
main(){int n=24;while(n--){putchar("STZQ"[n%4]^n);}}
// Prints FLAGBHEC^TY_ZP][V\QWRXUS

## Source

- Repository: `p4-team/ctf`
- Path: `2016-08-21-bioterra-ctf/zip/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-08-21-bioterra-ctf/zip/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
