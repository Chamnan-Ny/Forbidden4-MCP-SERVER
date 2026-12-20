# Cipherception

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-30304F1AEB87BF06`
> Repository: ctfs/write-ups-2015
> Original path: sCTF-2015/crypto/Cipherception/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/sCTF-2015/crypto/Cipherception/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** SCTF 2015
**Difficulty:** 

## Description

To begin solving the problem one must recognize that all the plain-text words given within the problems are simple encryption methods. With this in mind, and the obvious direction of the arrow, one can backtrack the ciphers to gain the plain-text. B64 > Atbash > 8Caesar > 5Affine2 Once the Atbash had been obtain, the chain of decryption is kept going: Atbash to Caesar with shift of 8: Affine with A coefficient of 5, B coefficient of 2. User had to remove all unnecessary plaintexts before running throgh Affine. The key has now been successfully extracted.

## Concept

To begin solving the problem one must recognize that all the plain-text words given within the problems are simple encryption methods. With this in mind, and the obvious direction of the arrow, one can backtrack the ciphers to gain the plain-text. B64 > Atbash > 8Caesar > 5Affine2 Once the Atbash had been obtain, the chain of decryption is kept going: Atbash to Caesar with shift of 8: Affine with A coefficient of 5, B coefficient of 2. User had to remove all unnecessary plaintexts before running throgh Affine. The key has now been successfully extracted.

## Objective

Reproduce the documented solution for Cipherception and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Phases

### analysis: Writeup

To begin solving the problem one must recognize that all the plain-text words given within the problems are simple encryption methods. With this in mind, and the obvious direction of the arrow, one can backtrack the ciphers to gain the plain-text. B64 > Atbash > 8Caesar > 5Affine2 Once the Atbash had been obtain, the chain of decryption is kept going: Atbash to Caesar with shift of 8: Affine with A coefficient of 5, B coefficient of 2. User had to remove all unnecessary plaintexts before running

**Expected:** Base64: 8 gl tl 10 fdan yd ld Ygv rvz bd pmjpzd_fxcybctv_abllbcl
...
Atbash: 8 to go 10 uwzm bw ow Bte iea yw knqkaw_ucxbyxge_zyooyxo
...
8Caesar: 8 lg yg 10 more to go Tlw aws qo cficso_muptqpyw_rqggqpg
...
Caesar: Tlw aws qo cficso_muptqpyw_rqggqpg
Affine: The key is always_continue_digging

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `sCTF-2015/crypto/Cipherception/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/sCTF-2015/crypto/Cipherception/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
