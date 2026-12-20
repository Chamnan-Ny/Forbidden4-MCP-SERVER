# Back to the basics, re, 293p

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-33E19E090BA76DE4`
> Repository: p4-team/ctf
> Original path: 2018-06-23-google-ctf/back_to_the_basics/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-23-google-ctf/back_to_the_basics/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2018 06 23 Google CTF
**Difficulty:** 

## Description

Public 2018 06 23 google ctf write-up for Back to the basics, re, 293p.

## Concept

Public 2018 06 23 google ctf write-up for Back to the basics, re, 293p.

## Objective

Reproduce the documented solution for Back to the basics, re, 293p and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
2001 POKE  03397, 00069 : POKE  03398, 00013
2002 POKE  1024 +  CHKOFF +  1, 81:POKE  55296 +  CHKOFF +  1, 7
2004 ES =  03741 : EE =  04981 : EK =  148
2005 FOR  I =  ES TO  EE : K =  ( PEEK (I) +  EK ) AND  255 : POKE  I, K : NEXT  I
2009 POKE  1024 +  CHKOFF +  1, 87

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
2010 V =  0.6666666666612316235641 -  0.00000000023283064365386962890625 : G =  0
2020 BA =  ASC ( MID$ (P$, 1, 1) )
2021 BB =  ASC ( MID$ (P$, 2, 1) )
2025 P0 =  0:P1 =  0:P2 =  0:P3 =  0:P4 =  0:P5 =  0:P6 =  0:P7 =  0:P8 =  0:P9 =  0:PA =  0:PB =  0:PC =  0
2030 IF  BA AND  1 THEN  P0 =  0.062500000001818989403545856475830078125
2031 IF  BA AND  2 THEN  P1 =  0.0156250000004547473508864641189575195312
2032 IF  BA AND  4 THEN  P2 =  0.0039062500001136868377216160297393798828
2033 IF  BA AND  8 THEN  P3 =  0.0009765625000284217094304040074348449707
2034 IF  BA AND  16 THEN  P4 =  0.0002441406250071054273576010018587112427
2035 IF  BA AND  32 THEN  P5 =  0.0000610351562517763568394002504646778107
2036 IF  BA AND  64 THEN  P6 =  0.0000152587890629440892098500626161694527
2037 IF  BA AND  128 THEN  P7 =  0.0000038146972657360223024625156540423632
2040 IF  BB AND  1 THEN  P8 =  0.0000009536743164340055756156289135105908
2031 IF  BB AND  2 THEN  P9 =  0.0000002384185791085013939039072283776477
2032 IF  BB AND  4 THEN  PA =  0.0000000596046447771253484759768070944119
2033 IF  BB AND  8 THEN  PB =  0.000000014901161194281337118994201773603
2034 IF  BB AND  16 THEN  PC =  0.00000000372529

## Source

- Repository: `p4-team/ctf`
- Path: `2018-06-23-google-ctf/back_to_the_basics/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-06-23-google-ctf/back_to_the_basics/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
