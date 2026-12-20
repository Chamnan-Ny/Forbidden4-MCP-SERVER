# BabySSS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9505E1CB4C6EE0F9`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2022/BabySSS/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202022/BabySSS/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** HITCON CTF 2022
**Difficulty:** 

## Description

I implemented a toy Shamir's Secret Sharing for fun. Can you help me check is there any issues with this?

## Concept

I implemented a toy Shamir's Secret Sharing for fun. Can you help me check is there any issues with this?

## Objective

Reproduce the documented solution for BabySSS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

First we know $$ y = f(x) = a_0 + a_1 x + a_2 x^2 + \cdots $$ So for each shares $(x_i, y_i)$ we can derive an equation $y \equiv a_0 \pmod{x}$, and use Chinese Remainder Theorem to get $a_0 \<REDACTED_FLAG>(x_0, x_1, \cdots)}$. With some testing we can see the LCM of those $x$ is much bigger than $2^{64}$, so we already know the exact value of $a_0$ (aka constant term of $f(x)$). By doing the same with $(x_i, (y_i - a_0) / x_i)$ we can get $a_1$. Repeat this to recover all the coefficien

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2022/BabySSS/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202022/BabySSS/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
