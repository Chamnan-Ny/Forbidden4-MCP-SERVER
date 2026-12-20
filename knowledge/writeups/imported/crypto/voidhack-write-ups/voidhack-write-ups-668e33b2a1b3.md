# Sharif CTF 8

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-944388C7D02489FD`
> Repository: VoidHack/write-ups
> Original path: SharifCTF 8/crypto/fHash/README.md
> Source: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/SharifCTF%208/crypto/fHash/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** SharifCTF 8
**Difficulty:** 

## Description

Category: | Points: | Writeup Author Crypto | 200 | MiKHalyCH Description: We designed a hash function called "fHash". fHash takes a message (M), as well as two initialization values, designated as left (hl) and right (hr). You can find the implementation of fHash here. Let M1 = '7368617269666374'. Notice that fHash('7575', 'A8A8', M1) = '260c01da'. Find M2 ≠ M1, as well as two initialization values hl and hr, such that fHash(hl, hr, M2) = '260c01da'. That is, find a second-preimage for M1. Each of hl and hr must be two bytes, while M2 must be 8 bytes.

## Concept

Category: | Points: | Writeup Author Crypto | 200 | MiKHalyCH Description: We designed a hash function called "fHash". fHash takes a message (M), as well as two initialization values, designated as left (hl) and right (hr). You can find the implementation of fHash here. Let M1 = '7368617269666374'. Notice that fHash('7575', 'A8A8', M1) = '260c01da'. Find M2 ≠ M1, as well as two initialization values hl and hr, such that fHash(hl, hr, M2) = '260c01da'. That is, find a second-preimage for M1. Each of hl and hr must be two bytes, while M2 must be 8 bytes.

## Objective

Reproduce the documented solution for Sharif CTF 8 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

As we can see, algo splits M1 into 4 blocks. We don't need to search values for all 4 iterations. Only for first. Now our task in searching new hl_, hr_, m that gives same value at first iteration, as initial hl, hr, M1[:4]. It's easy to use random bruteforce here, because we just need to get same md5(hr_+m)[:4], not full collision. Then we can brute hl_ and get new values for old hash: hl_, hr_, m+M1[4:]

## Source

- Repository: `VoidHack/write-ups`
- Path: `SharifCTF 8/crypto/fHash/README.md`
- Commit: `d9f8d0114ebdbc43f7b8eb2a367d39aad396faba`
- URL: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/SharifCTF%208/crypto/fHash/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
