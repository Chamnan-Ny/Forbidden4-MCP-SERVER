# LINCHAN

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68A06D8C0C7DDA6A`
> Repository: amirali-cheraghi-cyber/olympics-ctf-2026-writeups
> Original path: challenges/LINCHAN/README.md
> Source: https://github.com/amirali-cheraghi-cyber/olympics-ctf-2026-writeups/blob/891f27238701e2a460b4b94721129c6266120924/challenges/LINCHAN/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** OLYMPICS CTF 2026
**Difficulty:** 

## Description

Challenge: LINCHAN Category: Cryptography Platform: OLYMPICS CTF 2026 Environment: Kali Linux Flag: <REDACTED_FLAG>

## Concept

Challenge: LINCHAN Category: Cryptography Platform: OLYMPICS CTF 2026 Environment: Kali Linux Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for LINCHAN and recover the flag.

## Prerequisites

- Install: sudo apt install -y python3 python3-pip gcc xz-utils; pip3 install --user cryptography

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TL;DR
- Matrices over GF(2)
- Conjugation
- KDF

## Tools

curl, python, file

## Phases

### analysis: TL;DR

LINCHAN is a custom cryptographic construction based on matrices over GF(2). The challenge generates several collections of 32 × 32 binary matrices. Some collections are related by conjugation with a secret invertible matrix: The same secret matrices S are later used as input to a SHAKE256-based key derivation function. The resulting key protects the flag with ChaCha20-Poly1305. The intended attack was approximately: The important weakness is that information about the hidden conjugation structu

**Expected:** D = S C S⁻¹
...
output.txt
    │
    ├── Base85 decode
    │
    ├── zlib decompress
    │
    └── JSON
         │
         ├── 112 matrix boxes
         │
         ├── identify conjugate pairs
         │
         ├── recover S over GF(2)
         │
         ├── derive SHAKE256 key
         │
         └── decrypt ChaCha20-Poly1305
                    │
                    ▼
                  FLAG

### analysis: Matrices over GF(2)

The challenge represents binary matrices using 32-bit integers and performs arithmetic over: where addition corresponds to XOR.

**Expected:** GF(2)

### analysis: Conjugation

The secret relationship is: which can be rearranged into the linear equation:

**Expected:** D = S C S⁻¹
...
D S = S C

### analysis: KDF

The recovered matrices are canonicalized and passed through: to produce a 32-byte key.

**Expected:** SHAKE256

### analysis: AEAD

The flag is protected using: with: The AEAD itself is not the fundamental weakness. The vulnerability is the leakage of structural information that enables recovery of the secret matrices used by the KDF.

**Expected:** ChaCha20-Poly1305
...
AAD = b"linchan/v2"

## Failed Approaches / Negative Results

- how X was generated
- how many samples were used
- whether X was shared between matrices
- how histograms were normalized
- whether the fingerprint was calculated per matrix or per box

## Lessons Learned

- The important cryptographic concepts in this challenge are:

## Source

- Repository: `amirali-cheraghi-cyber/olympics-ctf-2026-writeups`
- Path: `challenges/LINCHAN/README.md`
- Commit: `891f27238701e2a460b4b94721129c6266120924`
- URL: https://github.com/amirali-cheraghi-cyber/olympics-ctf-2026-writeups/blob/891f27238701e2a460b4b94721129c6266120924/challenges/LINCHAN/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
