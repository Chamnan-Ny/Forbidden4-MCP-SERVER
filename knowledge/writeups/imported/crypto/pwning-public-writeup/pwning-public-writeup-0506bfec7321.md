# crypto314 rsabin

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B8FDE383CD6EA363`
> Repository: pwning/public-writeup
> Original path: hitcon2015/crypto314-rsabin/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/crypto314-rsabin/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Hitcon 2015
**Difficulty:** 

## Description

We are given the flag encrypted with naïve RSA, with a 314-bit modulus and the unusual exponent 31415926535897932384. Furthermore, looking carefully we can see that the flag is 50 bytes (400 bits), which is *greater* than the modulus size. Therefore, some information has been lost in the encryption process. The first step is to factor the modulus. cado-nfs works well for this, factoring the number in less than half an hour on my laptop. The primes are p = 123722643358410276082662590855480232574295213977 q = 164184701914508585475304431352949988726937945291 Now, gcd(e, (p-1)*(q-1)) == 16 and so e is *not* invertible. We can use the *pseudoinverse* d of e mod (p-1)*(q-1), a number such that cd

## Concept

We are given the flag encrypted with naïve RSA, with a 314-bit modulus and the unusual exponent 31415926535897932384. Furthermore, looking carefully we can see that the flag is 50 bytes (400 bits), which is *greater* than the modulus size. Therefore, some information has been lost in the encryption process. The first step is to factor the modulus. cado-nfs works well for this, factoring the number in less than half an hour on my laptop. The primes are p = 123722643358410276082662590855480232574295213977 q = 164184701914508585475304431352949988726937945291 Now, gcd(e, (p-1)*(q-1)) == 16 and so e is *not* invertible. We can use the *pseudoinverse* d of e mod (p-1)*(q-1), a number such that cd

## Objective

Reproduce the documented solution for crypto314 rsabin and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

We are given the flag encrypted with naïve RSA, with a 314-bit modulus and the unusual exponent 31415926535897932384. Furthermore, looking carefully we can see that the flag is 50 bytes (400 bits), which is *greater* than the modulus size. Therefore, some information has been lost in the encryption process. The first step is to factor the modulus. cado-nfs works well for this, factoring the number in less than half an hour on my laptop. The primes are p = 1237226433584102760826625908554802325742

**Expected:** gives us 64 bits, and then bruteforce for the remaining 22 bits, which is completely feasible.

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2015/crypto314-rsabin/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/crypto314-rsabin/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
