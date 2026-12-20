# leaky crypto

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD1E45815FAB4340`
> Repository: pwning/public-writeup
> Original path: hackasat2020/leaky_crypto/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2020/leaky_crypto/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Hackasat 2020
**Difficulty:** 

## Description

My crypto algorithm runs in constant time, so I'm safe from sidechannel leaks, right? Note: To clarify, the sample data is plaintext inputs, NOT ciphertext You'll need these files to solve the challenge. https://generated.2020.hackasat.com/leaky/leaky-papa45187foxtrot.tar.bz2 We are given two files inside the .tar.bz2: Readme.txt test.txt The first contains some information about an AES key (the first 6 bytes are given, rest is unknown), and an ECB encrypted ciphertext. The second contains a plaintext to timing mapping, for 10000 plaintexts.

## Concept

My crypto algorithm runs in constant time, so I'm safe from sidechannel leaks, right? Note: To clarify, the sample data is plaintext inputs, NOT ciphertext You'll need these files to solve the challenge. https://generated.2020.hackasat.com/leaky/leaky-papa45187foxtrot.tar.bz2 We are given two files inside the .tar.bz2: Readme.txt test.txt The first contains some information about an AES key (the first 6 bytes are given, rest is unknown), and an ECB encrypted ciphertext. The second contains a plaintext to timing mapping, for 10000 plaintexts.

## Objective

Reproduce the documented solution for leaky crypto and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Given that the challenge implied a timing attack on AES, the obvious choice would be Cache-timing attacks on AES by djb in 2005. However, a quick test shows that this does not apply, and the provided data doesn't allow us to obtain information via this. However, something related to this must work, so we find a paper that references the above paper. Cache-Collision Timing Attacks Against AES by Bonneau and Mironov in 2006. This one appears more promising. Let's call any arbitrary plaintext P and

**Expected:** shows that this does not apply, and the provided data doesn't allow us to obtain information via this.

## Source

- Repository: `pwning/public-writeup`
- Path: `hackasat2020/leaky_crypto/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2020/leaky_crypto/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
