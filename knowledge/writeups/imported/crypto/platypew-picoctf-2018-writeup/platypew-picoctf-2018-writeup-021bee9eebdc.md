# Super Safe RSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-482E2C98521C7DF7`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: Cryptography/Super Safe RSA/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Cryptography/Super%20Safe%20RSA/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Dr. Xernon made the mistake of rolling his own crypto.. Can you find the bug and decrypt the message? Connect with nc 2018shell1.picoctf.com 6262.

## Concept

Dr. Xernon made the mistake of rolling his own crypto.. Can you find the bug and decrypt the message? Connect with nc 2018shell1.picoctf.com 6262.

## Objective

Reproduce the documented solution for Super Safe RSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, python

## Phases

### exploitation: Solution

The first thing that comes to mind is to factorise _n_, to get the totient, and generate the private key. We use msieve as our factorising tool. Just factorise the primes, and get _p_ and _q_. A Python script is needed to decrypt the ciphertext and get the flag Working solution solve.py

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `Cryptography/Super Safe RSA/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Cryptography/Super%20Safe%20RSA/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
