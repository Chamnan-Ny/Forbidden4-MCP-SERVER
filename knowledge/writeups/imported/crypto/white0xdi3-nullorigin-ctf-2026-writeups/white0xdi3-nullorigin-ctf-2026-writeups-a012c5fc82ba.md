# 11-cartouche

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AFF3D37EF0E855E3`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: crypto/11-cartouche.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/11-cartouche.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

nand.bin — 2,214,592,512 bytes of raw NAND: 4096+128-byte pages, 64-page blocks, 8192 blocks, two planes interleaved one slot at a time, worn blocks, bad-block markers, erased and partially erased blocks, and per-page CRC/ECC-looking spare bytes. recover.elf — a stripped static ELF that refuses to run without a service token that doesn't ship. It contains the plane de-interleave logic, the address-seeded data randomizer, and the rank/unrank routines. cartouche.sealed — AES-256-GCM under SHA-256(rank as 56 big-endian bytes) — nothing else is concatenated into the key material.

## Concept

nand.bin — 2,214,592,512 bytes of raw NAND: 4096+128-byte pages, 64-page blocks, 8192 blocks, two planes interleaved one slot at a time, worn blocks, bad-block markers, erased and partially erased blocks, and per-page CRC/ECC-looking spare bytes. recover.elf — a stripped static ELF that refuses to run without a service token that doesn't ship. It contains the plane de-interleave logic, the address-seeded data randomizer, and the rank/unrank routines. cartouche.sealed — AES-256-GCM under SHA-256(rank as 56 big-endian bytes) — nothing else is concatenated into the key material.

## Objective

Reproduce the documented solution for 11-cartouche and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The mechanism
- Why it's separable at all

## Tools

python, file

## Phases

### analysis: The mechanism

The flaw is that the damage *is* the message. The device didn't store the key as data and didn't protect it with ECC. Instead it wrote the key by deliberately flipping 40 cells in an otherwise-constant recovery page, and the key is the combinatorial rank of that flip-position set: C(32768, 40) ≈ 2^440, so the recovered integer is 438 bits wide and uniformly distributed. Every reflex in the standard forensics kit — ECC decode, syndrome decoding, information-set decoding, file carving — is aimed a

Documented artifact:
rank = Σ_{i=0..39} C(pos_i, i+1)          # pos ascending, 0 ≤ pos < 32768

### analysis: Why it's separable at all

Real bit rot is present at the same order of magnitude (Poisson-distributed, mean 6 per copy) and is indistinguishable from payload within any single copy. Separation is only possible because the recovery page was programmed as 32 shadow copies at 32 physical addresses: the payload flips were *written*, so they're identical across the 8 copies burned after the key, while rot is independently random per copy. Measured flip counts per copy: The two populations separate cleanly on flip count. Major

**Expected:** [1,1,2,2,3,3,3,3,3,4,4,4,5,5,6,6,7,7,7,8,9,9,10,10,
 44,44,44,45,45,45,46,46]

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `crypto/11-cartouche.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/11-cartouche.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
