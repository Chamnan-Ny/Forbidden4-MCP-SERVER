# crypto250 pake

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-625A687E7BDF5AA2`
> Repository: pwning/public-writeup
> Original path: hitcon2016/crypto250-pake/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/crypto250-pake/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Hitcon 2016
**Difficulty:** 

## Description

The server will XOR the flag with 11 keys that are generated using SPEKE. The same prime is used for every round, but the secret password for each round is a number between 1 and 16. Naive brute force against the server is impossible because it would require 17 trillion connections. Instead, we will use the fact that if we open two connections to the server, we can make the server establish a key with itself. The result is that we will get two encrypted flags (K1 and K2) which are the same because the generated keys were the same: Now, for a single round, instead of just forwarding the public values between the connections, we can instead guess a password (number between 1 and 16) and use it

## Concept

The server will XOR the flag with 11 keys that are generated using SPEKE. The same prime is used for every round, but the secret password for each round is a number between 1 and 16. Naive brute force against the server is impossible because it would require 17 trillion connections. Instead, we will use the fact that if we open two connections to the server, we can make the server establish a key with itself. The result is that we will get two encrypted flags (K1 and K2) which are the same because the generated keys were the same: Now, for a single round, instead of just forwarding the public values between the connections, we can instead guess a password (number between 1 and 16) and use it

## Objective

Reproduce the documented solution for crypto250 pake and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup
- Writeup (command 2)

## Tools

netcat

## Phases

### analysis: Writeup

The server will XOR the flag with 11 keys that are generated using SPEKE. The same prime is used for every round, but the secret password for each round is a number between 1 and 16. Naive brute force against the server is impossible because it would require 17 trillion connections. Instead, we will use the fact that if we open two connections to the server, we can make the server establish a key with itself. The result is that we will get two encrypted flags (K1 and K2) which are the same becau

Documented artifact:
K1 = K2
flag ^ (K1,1) ^ (K1,2) ^ ... ^ K(1,11) = flag ^ (K2,1) ^ K(2,2) ^ ... ^ K(2,11)

### analysis: Writeup (command 2)

The server will XOR the flag with 11 keys that are generated using SPEKE. The same prime is used for every round, but the secret password for each round is a number between 1 and 16. Naive brute force against the server is impossible because it would require 17 trillion connections. Instead, we will use the fact that if we open two connections to the server, we can make the server establish a key with itself. The result is that we will get two encrypted flags (K1 and K2) which are the same becau

Documented artifact:
K1 ^ K(1,n) = K2 ^ K(2,n)
K1 ^ K2 ^ K(1,n) ^ K(2,n) = 0

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2016/crypto250-pake/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/crypto250-pake/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
