# mixed cipher

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-141905834657A982`
> Repository: pwning/public-writeup
> Original path: twctf2018/mixed_cipher/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/mixed_cipher/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

We have a network service where we can get the flag encrypted with AES with the IV thrown away and the AES key encrypted with RSA. We can query AES and RSA encryptions, and RSA decryptions with only the least significant byte of the output.

## Concept

We have a network service where we can get the flag encrypted with AES with the IV thrown away and the AES key encrypted with RSA. We can query AES and RSA encryptions, and RSA decryptions with only the least significant byte of the output.

## Objective

Reproduce the documented solution for mixed cipher and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

We first need to recover the AES key. We have the AES key encrypted with RSA. We can decrypt RSA, but we only get the least significant byte of the output. We can use this to decrypt the whole AES key by an RSA LSB oracle, but first we need to recover N, the modulus.

**Expected:** output.

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/mixed_cipher/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/mixed_cipher/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
