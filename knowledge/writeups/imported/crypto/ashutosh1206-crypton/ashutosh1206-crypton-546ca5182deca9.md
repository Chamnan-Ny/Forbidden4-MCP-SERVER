# CBC IV Detection - Detecting IV in CBC mode

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C0E3361F4EF49BAB`
> Repository: ashutosh1206/Crypton
> Original path: Block-Cipher/CBC-IV-Detection/README.md
> Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Block-Cipher/CBC-IV-Detection/README.md#detecting-iv-in-cbc-mode
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Prerequisites: 1. CBC mode of encryption 2. Block Size detection

## Concept

Prerequisites: 1. CBC mode of encryption 2. Block Size detection

## Objective

Apply the documented Detecting IV in CBC mode technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Prerequisites: 1. CBC mode of encryption 2. Block Size detection
- Detecting IV in CBC mode

## Tools

python

## Phases

### analysis: Recognize Detecting IV in CBC mode

Prerequisites: 1. CBC mode of encryption 2. Block Size detection

### exploitation: Detecting IV in CBC mode

Apply the documented detecting iv in cbc mode technique with challenge-specific parameters and inspect the result.

Documented artifact:
p1 = D(c1) xor iv
    p2 = D(c2) xor c1
    p3 = D(c3) xor c2

### analysis: Detecting IV in CBC mode (implementation 2)

Apply the documented detecting iv in cbc mode technique with challenge-specific parameters and inspect the result.

Documented artifact:
p1' = D(c1) xor iv
    p2' = D("\x00"*blocksize) xor c1
    p3' = D(c3 = c1) xor "\x00"*blocksize = D(c1)

## Source

- Repository: `ashutosh1206/Crypton`
- Path: `Block-Cipher/CBC-IV-Detection/README.md`
- Commit: `30c090647c110cf76c068e4b1fdfd158032b44a6`
- URL: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Block-Cipher/CBC-IV-Detection/README.md#detecting-iv-in-cbc-mode
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Block-Cipher/CBC-IV-Detection/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
