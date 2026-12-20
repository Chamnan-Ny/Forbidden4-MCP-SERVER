# Share

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9BCE8B9FB80E12E3`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2023/Share/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202023/Share/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** HITCON CTF 2023
**Difficulty:** 

## Description

I hope I actually implemented Shamir Secret Sharing correctly this year. I am pretty sure you won't be able to guess my secret even when I give you all but one share.

## Concept

I hope I actually implemented Shamir Secret Sharing correctly this year. I am pretty sure you won't be able to guess my secret even when I give you all but one share.

## Objective

Reproduce the documented solution for Share and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

The vulnerability is how it generates the polynomial coefficient: getRandomRange(0, self.p - 1). Reading the docs, we know getRandomRange(a, b) generates a number between $[a, b)$, so the coefficient will be in $[0, p-2]$. In other words, the coefficient will never be $p-1$. So if we define a polynomial $f(x)$ as: $$ f(x)=-x^{n-1}+g(x) $$ Since $\deg g(x)=n-2$, we can do a simple substitution to interpolate an unique $g(x)$ using our $n-1$ shares. Since the coefficient of $x^{n-1}$ is $-1$, this

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2023/Share/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202023/Share/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
