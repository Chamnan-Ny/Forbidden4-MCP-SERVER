# oneTimePad2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-88B940E8E86F5566`
> Repository: pwning/public-writeup
> Original path: 0ctf2017/oneTimePad2/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/0ctf2017/oneTimePad2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 0 CTF 2017
**Difficulty:** 

## Description

We're given ciphertext and the script that generated it. process1(m,k) in the script returns (m*k)2, where m and k are (integer representations of) elements in GF(2128) defined by the polynomial P. process2(a,b) in the script returns a*b where a and b are 2x2 matrices defined over the field. nextrand(rand) in the script returns newrand, where [[newrand],[1]] = [[A,B],[0,1]]N * [[rand],[1]], and A, B are known values, and sets N to N2 treating N as an element of the field. We can also calculate r1 and r2 = nextrand(r1) from the ciphertext and partial plaintext (where [[r2],[1]] = [[A,B],[0,1]]N * [[r1],[1]]), and the goal is to recover N, so we can decrypt the remaining ciphertext. Note that the matrix [[A,B],[0,1]] is diagonalizable, so we can decompose it as P * D * P-1, where D is a diagonal matrix and P is invertible. Note also that (P * D * P-1)N = P * DN * P-1, and DN can be calcula

## Concept

We're given ciphertext and the script that generated it. process1(m,k) in the script returns (m*k)2, where m and k are (integer representations of) elements in GF(2128) defined by the polynomial P. process2(a,b) in the script returns a*b where a and b are 2x2 matrices defined over the field. nextrand(rand) in the script returns newrand, where [[newrand],[1]] = [[A,B],[0,1]]N * [[rand],[1]], and A, B are known values, and sets N to N2 treating N as an element of the field. We can also calculate r1 and r2 = nextrand(r1) from the ciphertext and partial plaintext (where [[r2],[1]] = [[A,B],[0,1]]N * [[r1],[1]]), and the goal is to recover N, so we can decrypt the remaining ciphertext. Note that the matrix [[A,B],[0,1]] is diagonalizable, so we can decompose it as P * D * P-1, where D is a diagonal matrix and P is invertible. Note also that (P * D * P-1)N = P * DN * P-1, and DN can be calcula

## Objective

Reproduce the documented solution for oneTimePad2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- oneTimePad2 - Crypto Challenge

## Tools

radare2, sage

## Phases

### analysis: oneTimePad2 - Crypto Challenge

We're given ciphertext and the script that generated it. process1(m,k) in the script returns (m*k)2, where m and k are (integer representations of) elements in GF(2128) defined by the polynomial P. process2(a,b) in the script returns a*b where a and b are 2x2 matrices defined over the field. nextrand(rand) in the script returns newrand, where [[newrand],[1]] = [[A,B],[0,1]]N * [[rand],[1]], and A, B are known values, and sets N to N2 treating N as an element of the field. We can also calculate r

Documented artifact:
<REDACTED_FLAG>

**Expected:** [[r2],[1]] = (P * D * P**-1)**N * [[r1],[1]] = P * D**N * P**-1 * [[r1],[1]]
P**-1 * [[r2],[1]] = D**N * (P**-1 * [[r1],[1]])

## Source

- Repository: `pwning/public-writeup`
- Path: `0ctf2017/oneTimePad2/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/0ctf2017/oneTimePad2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
