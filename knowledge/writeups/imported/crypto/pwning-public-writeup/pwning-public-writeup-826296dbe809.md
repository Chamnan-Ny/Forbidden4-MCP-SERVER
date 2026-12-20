# crypto150 pake++

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7892AA074D2932A8`
> Repository: pwning/public-writeup
> Original path: hitcon2016/crypto150-pake++/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/crypto150-pake++/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Hitcon 2016
**Difficulty:** 

## Description

The server will XOR the flag with two keys that are generated using SPEKE. The two keys are generated using two primes selected at random from a list of primes. We are able to decrypt the flag without breaking SPEKE by using the properties of XOR. By opening 3 connections to the server, we can exploit the situation when: Connection 1 (first prime) and connection 2 (first prime) are the same Connection 1 (second prime) and connection 3 (first prime) are the same Connection 2 (second prime) and connection 3 (second prime) are the same If we XOR the outputs of those situations, we get the unencrypted flag (where K(n,m) is the generated key for connection n and m): Since the primes are chosen un

## Concept

The server will XOR the flag with two keys that are generated using SPEKE. The two keys are generated using two primes selected at random from a list of primes. We are able to decrypt the flag without breaking SPEKE by using the properties of XOR. By opening 3 connections to the server, we can exploit the situation when: Connection 1 (first prime) and connection 2 (first prime) are the same Connection 1 (second prime) and connection 3 (first prime) are the same Connection 2 (second prime) and connection 3 (second prime) are the same If we XOR the outputs of those situations, we get the unencrypted flag (where K(n,m) is the generated key for connection n and m): Since the primes are chosen un

## Objective

Reproduce the documented solution for crypto150 pake++ and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

netcat

## Phases

### analysis: Writeup

The server will XOR the flag with two keys that are generated using SPEKE. The two keys are generated using two primes selected at random from a list of primes. We are able to decrypt the flag without breaking SPEKE by using the properties of XOR. By opening 3 connections to the server, we can exploit the situation when: Connection 1 (first prime) and connection 2 (first prime) are the same Connection 1 (second prime) and connection 3 (first prime) are the same Connection 2 (second prime) and co

Documented artifact:
= (flag ^ K(1,2) ^ K(1,3)) ^ (flag ^ K(1,2) ^ K(2,3)) ^ (flag ^ K(1,3) ^ K(2,3))
 = flag

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2016/crypto150-pake++/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/crypto150-pake++/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
