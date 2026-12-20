# Crib Drag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8BA9C9FD4FEB6D0C`
> Repository: ctfs/write-ups-2015
> Original path: sCTF-2015/crypto/Crib Drag/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/sCTF-2015/crypto/Crib%20Drag/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** SCTF 2015
**Difficulty:** 

## Description

Using our google-fu, two very great resources emerge... link 1 link 2 After loading the python in, we start guessing cribs. That's pretty much it. To find the key, we just xor the hex of our plain text with the encrypted to get the flag.

## Concept

Using our google-fu, two very great resources emerge... link 1 link 2 After loading the python in, we start guessing cribs. That's pretty much it. To find the key, we just xor the hex of our plain text with the encrypted to get the flag.

## Objective

Reproduce the documented solution for Crib Drag and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

python

## Phases

### analysis: Writeup

Using our google-fu, two very great resources emerge... link 1 link 2 After loading the python in, we start guessing cribs. That's pretty much it. To find the key, we just xor the hex of our plain text with the encrypted to get the flag.

Documented artifact:
"the" gives nothing good.
"you" gives "hav". We should try "have"
"have" gives "youl". We should try "youll"
"youll" gives "havef". We should try "havefun"
"havefun" gives "youllne". We should try "youllnever"
"youllnever" gives "havefungue". We should try "havefunguessing"
"havefunguessing" gives "youllneverguess"

**Expected:** xor 2d0710181b01111f0817171401071c11091a0a with 796f756c6c6e65766572677565737374686973
output 54686574776f74696d65706164746f65617379
hextoascii 54686574776f74696d65706164746f65617379 to Thetwotimepadtoeasy

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `sCTF-2015/crypto/Crib Drag/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/sCTF-2015/crypto/Crib%20Drag/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
