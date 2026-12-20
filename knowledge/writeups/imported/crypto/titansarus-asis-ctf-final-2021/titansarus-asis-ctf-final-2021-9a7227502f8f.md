# Stairs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7382617BE785D1D3`
> Repository: titansarus/ASIS-CTF-Final-2021
> Original path: stairs/Readme.md
> Source: https://github.com/titansarus/ASIS-CTF-Final-2021/blob/b2757abd7447a3bc8e5c073c31cf9bfbaeb59d19/stairs/Readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** ASIS CTF Final 2021
**Difficulty:** 

## Description

It's quite similar to public crypto-system, or the fear of climbing stairs, except in its specific focus. After connecting to the server, we get this: \[E\]ncryption function is: \[T\]ry encryption!, gets an input and encrpyts it using the encyption function. \[P\]ublic key, gives the public key which changes everytime a new connection is made.

## Concept

It's quite similar to public crypto-system, or the fear of climbing stairs, except in its specific focus. After connecting to the server, we get this: \[E\]ncryption function is: \[T\]ry encryption!, gets an input and encrpyts it using the encyption function. \[P\]ublic key, gives the public key which changes everytime a new connection is made.

## Objective

Reproduce the documented solution for Stairs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

netcat, python

## Phases

### analysis: Writeup

This problem can be solved easily by some algebraic acts! The idea is to use terms with different degrees to construct higher and lower degrees. For example, by setting the m=0, we have M^5 + M. Afterward by setting m=+/- 1 we have (M+1)^5 + M + 1 and (M-1)^5 + M - 1 respectively. By adding/subtracting the two later terms, we can achieve new terms with degrees 3 and 4. Now we can build terms with degree 8 in 2 ways. The first one is squaring the 4th-degree term. The other way is to multiply 3rd-

## Source

- Repository: `titansarus/ASIS-CTF-Final-2021`
- Path: `stairs/Readme.md`
- Commit: `b2757abd7447a3bc8e5c073c31cf9bfbaeb59d19`
- URL: https://github.com/titansarus/ASIS-CTF-Final-2021/blob/b2757abd7447a3bc8e5c073c31cf9bfbaeb59d19/stairs/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
