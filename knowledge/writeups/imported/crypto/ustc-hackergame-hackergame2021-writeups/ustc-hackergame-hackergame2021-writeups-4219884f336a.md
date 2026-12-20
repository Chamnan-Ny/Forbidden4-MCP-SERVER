# 去吧！追寻自由的电波

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A9375BBA3D047D1A`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/iriszero/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/iriszero/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for 去吧！追寻自由的电波.

## Concept

Reproduce the documented solution for 去吧！追寻自由的电波 and recover the flag.

## Objective

Reproduce the documented solution for 去吧！追寻自由的电波 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
p = NextPrime[Fold[Mod[#1 * ModularInverse[#2, x], x] &, x - 1, Range[y + 1, x - 1]]];

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
(* value10是value[-1] *)
value = NextPrime[value10, #] & /@ Range[-9, 0];
NCESolveM[nv_, c_, e_] := PowerMod[c, ModularInverse[e, Times @@ ((# - 1) & /@ nv)], Times @@ nv];
q = NextPrime[NCESolveM[value, valueQ, e]];

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
m = NCESolveM[{p, q}, c, e];

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
StringJoin @@ (FromCharacterCode[FromDigits[#, 16]] &) /@ StringJoin /@ Partition[Characters[IntegerString[m, 16]], 2]

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/iriszero/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/iriszero/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
