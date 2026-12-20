# Random Shuffling Algorithm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8305F09E3E787C3`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2023/Random Shuffling Algorithm/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202023/Random%20Shuffling%20Algorithm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** HITCON CTF 2023
**Difficulty:** 

## Description

I think you already know what is this challenge about after seeing the challenge name :)

## Concept

I think you already know what is this challenge about after seeing the challenge name :)

## Objective

Reproduce the documented solution for Random Shuffling Algorithm and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Suppose there is no shuffling, we can take 11 encryption and use CRT to get a polynomial $f(x)$ having $m_i$ as root when modulo $N=\prod_{j=0}^{11} n_j$, and coppersmith's method can be used to recover $m_i$. So a naive bruteforce would take $4^{11}$ invocations of coppersmith's method, which is not really feasible in 48 hours. While we don't know $c_{ij}$ is the ciphertext of which $m_i$, but we can multiply it together like this: $$ f_j(x) = \prod_{i=0}^{3} ((a_{ij} x + b_{ij})^{11} - c_{ij})

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2023/Random Shuffling Algorithm/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202023/Random%20Shuffling%20Algorithm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
