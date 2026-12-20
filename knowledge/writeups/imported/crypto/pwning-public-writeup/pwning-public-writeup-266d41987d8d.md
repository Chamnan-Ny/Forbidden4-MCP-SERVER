# revolutional secure angou

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F29C673536649CE4`
> Repository: pwning/public-writeup
> Original path: twctf2018/revolutional_secure_angou/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/revolutional_secure_angou/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

We get an RSA public key, an encrypted flag, and the generator ruby script:

## Concept

We get an RSA public key, an encrypted flag, and the generator ruby script:

## Objective

Reproduce the documented solution for revolutional secure angou and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, openssl, sage

## Phases

### exploitation: Solution

Note that q = e^(-1) (mod p). Then eq = 1 + kp where k is in the range [0, e]. Then ne = pqe = p + kp^2, so we have the following quadratic: kp^2 + p - ne = 0. Note that n and e are known from the public key, and we can brute force k. We can check each resulting quadratic and check for roots to see if one of them is p. Solution script in solve.sage.

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/revolutional_secure_angou/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/revolutional_secure_angou/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
