# tricks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AE9EB330C3156AAC`
> Repository: unswsecsoc/2025-k17-ctf
> Original path: crypto/tricks/writeup.md
> Source: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/crypto/tricks/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2025 K 17 CTF
**Difficulty:** 

## Description

We're given a Paillier-encrypted flag, and a program which will "tests" us by seeing if we understand the Paillier system by allowing us to input an encrypted message, performing a "trick" on it, and then checking if we can provide an encrypted version of the message with the trick applied. The idea is that Paillier encryption is homomorphic between two groups. tl;dr, $\mathrm{enc}(x)\cdot \mathrm{enc}(y) = \mathrm{enc}(x + y)$ (this also means $\mathrm{enc}(x)^y = \mathrm{enc}(xy)$). The tricks involve shifting/concatenating the strings, which are mathematically equivalent to multiplying the integer representations by a multiple of $256$ and adding! So it seems this system ensures we can performs "tricks" on an encrypted message, like the encrypted flag, without ever knowing what it actually is... ...except, the left shift trick, when performed on a message $\ge \frac n{256}$, will give

## Concept

We're given a Paillier-encrypted flag, and a program which will "tests" us by seeing if we understand the Paillier system by allowing us to input an encrypted message, performing a "trick" on it, and then checking if we can provide an encrypted version of the message with the trick applied. The idea is that Paillier encryption is homomorphic between two groups. tl;dr, $\mathrm{enc}(x)\cdot \mathrm{enc}(y) = \mathrm{enc}(x + y)$ (this also means $\mathrm{enc}(x)^y = \mathrm{enc}(xy)$). The tricks involve shifting/concatenating the strings, which are mathematically equivalent to multiplying the integer representations by a multiple of $256$ and adding! So it seems this system ensures we can performs "tricks" on an encrypted message, like the encrypted flag, without ever knowing what it actually is... ...except, the left shift trick, when performed on a message $\ge \frac n{256}$, will give

## Objective

Reproduce the documented solution for tricks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** 0 ----------------- n / 2 ----------------- n
                      ^---------here--------^

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** 0 ------ n / 4----- n / 2 ------- 3n / 4 -------- n
           ^-------- here -----------^

## Source

- Repository: `unswsecsoc/2025-k17-ctf`
- Path: `crypto/tricks/writeup.md`
- Commit: `87a8b7fa3a11676233f64ab30f1a040f182fcebc`
- URL: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/crypto/tricks/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
