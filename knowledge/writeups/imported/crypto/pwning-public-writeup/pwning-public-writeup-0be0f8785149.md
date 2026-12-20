# The Melancholy of Alice

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D9E36D592E9C5876`
> Repository: pwning/public-writeup
> Original path: twctf2020/the-melancholy-of-alice/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/the-melancholy-of-alice/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Twctf 2020
**Difficulty:** 

## Description

Carol "That's classified information." melancholy.7z

## Concept

Carol "That's classified information." melancholy.7z

## Objective

Reproduce the documented solution for The Melancholy of Alice and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

In this challenge, we are given 3 files: encrypt.py, ciphertext.txt and publickey.txt, where the two .txt files have been produced from encrypt.py, which is an implementation of the ElGamal encryption scheme. However, it decides to encrypt each character of the plaintext (flag) separately, rather than encrypting the plaintext as a whole. We abuse this in our solution. Additionally, we abuse the fact that q (explained below) has a few small factors. In short, the public key consists of the number

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2020/the-melancholy-of-alice/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/the-melancholy-of-alice/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
