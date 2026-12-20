# scs7

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5AC8FB7EC9740BB6`
> Repository: pwning/public-writeup
> Original path: twctf2018/scs7/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/scs7/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

We get a network service that sends us an encrypted flag and allows us to make 100 encryption queries.

## Concept

We get a network service that sends us an encrypted flag and allows us to make 100 encryption queries.

## Objective

Reproduce the documented solution for scs7 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

The service seemed to use a base64-like encoding, run through a random substitution (different per each connection). Playing around with encryption revealed that it used base59, as encrypting v = chr(2 * 59) changed the first character compared to the encryption of u = chr(2 * 59 - 1). We grabbed an implementation of base58 from https://github.com/keis/base58/blob/master/base58.py and modified it to use base59 instead. We then gathered multiple encryption samples to derive the substitution and d

**Expected:** revealed that it used base59, as encrypting v = chr(2 * 59) changed the first character compared to the encryption of u = chr(2 * 59 - 1).

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/scs7/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/scs7/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
