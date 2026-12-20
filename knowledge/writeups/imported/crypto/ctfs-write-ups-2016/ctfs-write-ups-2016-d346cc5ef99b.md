# IceCTF-2016 : substituted-30

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AFD7C452BE921A28`
> Repository: ctfs/write-ups-2016
> Original path: icectf-2016/crypto/substituted-30/readme.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/crypto/substituted-30/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** IceCTF 2016
**Difficulty:** 

## Description

The use of the word substitute indicates that this may be a substitution cipher. This one happens to be based on letter frequency, so a quick Google search will pull up an English letter frequency list. Either manually, or using a Python script (like rawsec) substituting each letter for its partner in frequency, you will get the following output:

## Concept

The use of the word substitute indicates that this may be a substitution cipher. This one happens to be based on letter frequency, so a quick Google search will pull up an English letter frequency list. Either manually, or using a Python script (like rawsec) substituting each letter for its partner in frequency, you will get the following output:

## Objective

Reproduce the documented solution for IceCTF-2016 : substituted-30 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

python

## Phases

### analysis: Writeup

The use of the word substitute indicates that this may be a substitution cipher. This one happens to be based on letter frequency, so a quick Google search will pull up an English letter frequency list. Either manually, or using a Python script (like rawsec) substituting each letter for its partner in frequency, you will get the following output:

Documented artifact:
Hi!

Welcome to IceCTF!

I'll be your substitute flag for the day. For today, we are studying basic cryptography and its applications. Cryptography has a long history, although with the advent of computers it has gotten really complicated. Some simple old ciphers are the Caesar cipher, the Vigenere cipher, the substitution cipher, which is this one, and so on. Almost all of these ciphers are easily broken today with the help of computers. Some new encryption methods are AES, the current standard for encryption, along with RSA. Cryptography is a vast field and is very interesting though. So kick back, read up on some cool ciphers and have fun!

Oh and for your records my name is <REDACTED_FLAG>.

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `icectf-2016/crypto/substituted-30/readme.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/icectf-2016/crypto/substituted-30/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
