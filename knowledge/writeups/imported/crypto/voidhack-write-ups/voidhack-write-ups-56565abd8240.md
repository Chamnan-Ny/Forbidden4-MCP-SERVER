# Sharif CTF 8

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-73CA57EA298C403D`
> Repository: VoidHack/write-ups
> Original path: SharifCTF 8/crypto/DES/README.md
> Source: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/SharifCTF%208/crypto/DES/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** SharifCTF 8
**Difficulty:** 

## Description

Category: | Points: | Writeup Author Crypto | 50 | MiKHalyCH Description: See known_plaintexts.txt. There is a single unknown DES key K. All plain texts are encrypted under K, resulting in the corresponding cipher text. Can you find K? flag is <REDACTED_FLAG>

## Concept

Category: | Points: | Writeup Author Crypto | 50 | MiKHalyCH Description: See known_plaintexts.txt. There is a single unknown DES key K. All plain texts are encrypted under K, resulting in the corresponding cipher text. Can you find K? flag is <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Sharif CTF 8 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

There are just 2 interesting lines in known_plaintexts.txt: There are just 4 weak keys in DES. One of them is our answer.

Documented artifact:
ef17ae3946ebae4c -> f084cae61e607b05
f084cae61e607b05 -> ef17ae3946ebae4c

## Source

- Repository: `VoidHack/write-ups`
- Path: `SharifCTF 8/crypto/DES/README.md`
- Commit: `d9f8d0114ebdbc43f7b8eb2a367d39aad396faba`
- URL: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/SharifCTF%208/crypto/DES/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
