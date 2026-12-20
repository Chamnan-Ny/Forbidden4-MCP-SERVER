# crypto400 encryptor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-60304F23B6B2E8D5`
> Repository: pwning/public-writeup
> Original path: insomnihack-teaser2017/crypto400-encryptor/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/insomnihack-teaser2017/crypto400-encryptor/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Insomnihack Teaser 2017
**Difficulty:** 

## Description

We need your skillz because one Ggle car has become mad and tries to kill as many pedestrians as possible. Fortunately, we have recovered an encryptor that it uses to protect its firmware thanks to a master key of type INS{...}. Please help us, implement the corresponding decryptor and recover the master key that can be found in the provided ciphertext.

## Concept

We need your skillz because one Ggle car has become mad and tries to kill as many pedestrians as possible. Fortunately, we have recovered an encryptor that it uses to protect its firmware thanks to a master key of type INS{...}. Please help us, implement the corresponding decryptor and recover the master key that can be found in the provided ciphertext.

## Objective

Reproduce the documented solution for crypto400 encryptor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, gdb, file, radare2, z3

## Phases

### exploitation: Solution

We are provided an encryption program and a ciphertext file. The encryption program takes no parameters (i.e. no external key) so we "only" have to implement a decryption program. Opening the program in IDA, we see that it's almost entirely AVX2 instructions, which IDA doesn't decompile. We'll have to attack the assembly directly. Below, a "yword" is a 256-bit (32-byte) quantity, named after the ymmN 256-bit AVX2 registers. The main function has a fairly simple outer structure: load 19 constant

**Expected:** we see that it's almost entirely AVX2 instructions, which IDA doesn't decompile.

## Source

- Repository: `pwning/public-writeup`
- Path: `insomnihack-teaser2017/crypto400-encryptor/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/insomnihack-teaser2017/crypto400-encryptor/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
