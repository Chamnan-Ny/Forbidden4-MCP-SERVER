# Mind your Ps and Qs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9892A18CF8153B20`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: Mind_Your_Ps_and_Qs/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Mind_Your_Ps_and_Qs/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Factordb is a database of factorised numbers. We could try out n:

## Concept

Factordb is a database of factorised numbers. We could try out n:

## Objective

Reproduce the documented solution for Mind your Ps and Qs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Values
- Values (command 2)
- Factor db

## Tools

python, pycryptodome

## Phases

### analysis: Values

We have been given the following values:

Documented artifact:
Decrypt my super sick RSA:
c: 843044897663847841476319711639772861390329326681532977209935413827620909782846667
n: 1422450808944701344261903748621562998784243662042303391362692043823716783771691667
e: 65537

### analysis: Values (command 2)

We have been given the following values:

Documented artifact:
C = ciphertext
p and q = prime numbers
n = p * q
phi = (p-1) * (q-1)
e = some number that 1 < e < phi and gcd(e,phi) == 1 
d = e^(-1) mod phi

### analysis: Factor db

Factordb is a database of factorised numbers. We could try out n:

Documented artifact:
n = 2159947535959146091116171018558446546179 * 658558036833541874645521278345168572231473

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `Mind_Your_Ps_and_Qs/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Mind_Your_Ps_and_Qs/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
