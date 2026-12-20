# fastrology

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CA7F1E47AE76579A`
> Repository: justcatthefish/ctf-writeups
> Original path: 2023-04-14-PlaidCTF2023/crypto_fastrology/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/crypto_fastrology/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023 04 14 PlaidCTF 2023
**Difficulty:** 

## Description

Any ol' pirate knows how to navigate by the stars, but only a great one knows how to do it fast. Let's see which one you are. nc fastrology.chal.pwni.ng 1337

## Concept

Any ol' pirate knows how to navigate by the stars, but only a great one knows how to do it fast. Let's see which one you are. nc fastrology.chal.pwni.ng 1337

## Objective

Reproduce the documented solution for fastrology and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solutions

## Tools

netcat, z3

## Phases

### exploitation: Solutions

Just rewrite it in z3. Read my teammate's writeup for another challenge on how to rewrite chromium's Math.random() in z3. But oh no! It's too slow. So we shipped our own code (and you use it exactly the same as z3, apart from the fact that >> does what you expect it to do).

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2023-04-14-PlaidCTF2023/crypto_fastrology/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/crypto_fastrology/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
