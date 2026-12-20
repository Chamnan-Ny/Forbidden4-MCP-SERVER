# 12-lastpage

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AEC0033B05295E4F`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: crypto/12-lastpage.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/12-lastpage.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Lastpage.jar — name-mangled, string-pooled JVM bytecode that evaluates a trilinear form against records.bin. Its embedded resource META-INF/o/notes.txt carries an honest security note and — load-bearing — the canonical ordering needed for a factorization. records.bin (539 MB) — the 512³ = 134,217,728 entries of the tensor as little-endian uint32, in 32,768 slots of 4,096 entries each, followed by a 64-byte trailer (crc32 | start_index | pad). Slots are written shuffled; the trailing index is not optional. lastpage.sealed — AES-256-GCM under SHA-256(SHA-256(canonical factor bytes)) — the seal helper hashes the secret twice to derive the key.

## Concept

Lastpage.jar — name-mangled, string-pooled JVM bytecode that evaluates a trilinear form against records.bin. Its embedded resource META-INF/o/notes.txt carries an honest security note and — load-bearing — the canonical ordering needed for a factorization. records.bin (539 MB) — the 512³ = 134,217,728 entries of the tensor as little-endian uint32, in 32,768 slots of 4,096 entries each, followed by a 64-byte trailer (crc32 | start_index | pad). Slots are written shuffled; the trailing index is not optional. lastpage.sealed — AES-256-GCM under SHA-256(SHA-256(canonical factor bytes)) — the seal helper hashes the secret twice to derive the key.

## Objective

Reproduce the documented solution for 12-lastpage and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Why `R = n` and not `R < n

## Phases

### analysis: Why `R = n` and not `R < n`

At a lower rank like R = 450 < n = 600, the first reflex any solver reaches for — the rank of the mode-1 unfolding — would return 450 and immediately announce "low rank." At R = n, that probe instead returns full rank: The only surviving tell is that the matrix pencil M(w1)M(w2)^-1 has a completely split characteristic polynomial over F_p — probability ≈ 1/n! for a random matrix, and no standard forensics battery computes the characteristic polynomial of a 512×512 matrix over a finite field. The

Documented artifact:
mode-1 unfolding rank = 512 of 512 -- FULL, no low-rank tell

**Expected:** return 450 and immediately announce "low rank.

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `crypto/12-lastpage.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/12-lastpage.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
