# Drunken Sailor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6AA330BB1B229B4F`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: crypto/crypto-drunken-sailor/writeup.md
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/crypto/crypto-drunken-sailor/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

The first thing to observe is that the parameters are quite non-standard. The security is significantly lowered, with roughly 2^32 possible keys (which in principle would be vulnerable to bruteforce in real life, hopefully not in a 24h ctf). More importantly, the shape of the parameters is changed: we have few primes with much larger allowed exponents. This is not a vulnerability in itself (CSIDH parameters are chosen the way they are mostly for efficiency), but opens the way for the next step. The key observation is that Alice does not check the "sign" of a point. After sampling the x coordinate to be a random element, if the y coordinate is over $F_p$ we say that the point is positive, oth

## Concept

The first thing to observe is that the parameters are quite non-standard. The security is significantly lowered, with roughly 2^32 possible keys (which in principle would be vulnerable to bruteforce in real life, hopefully not in a 24h ctf). More importantly, the shape of the parameters is changed: we have few primes with much larger allowed exponents. This is not a vulnerability in itself (CSIDH parameters are chosen the way they are mostly for efficiency), but opens the way for the next step. The key observation is that Alice does not check the "sign" of a point. After sampling the x coordinate to be a random element, if the y coordinate is over $F_p$ we say that the point is positive, oth

## Objective

Reproduce the documented solution for Drunken Sailor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Phases

### exploitation: Exploitation

Despite the exponents being chosen between -20 and 20, many steps in Alice's walk will cancel out. In practice, we will hit quite often keys where the resulting action has all exponents between -2 and 2. Since there are only 5^6 ~ 15000 such curves, we can precompute all of them, and start querying the server until we hit one of those. A match will occur after only a few tries, giving us the flag.

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `crypto/crypto-drunken-sailor/writeup.md`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/crypto/crypto-drunken-sailor/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
