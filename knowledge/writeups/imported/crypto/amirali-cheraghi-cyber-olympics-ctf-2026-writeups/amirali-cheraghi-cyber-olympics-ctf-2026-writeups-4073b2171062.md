# PANCAKE

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5EF426D54D07436D`
> Repository: amirali-cheraghi-cyber/olympics-ctf-2026-writeups
> Original path: challenges/PANCAKE/README.md
> Source: https://github.com/amirali-cheraghi-cyber/olympics-ctf-2026-writeups/blob/891f27238701e2a460b4b94721129c6266120924/challenges/PANCAKE/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Challenge: PANCAKE Category: Cryptography Status: Solved PANCAKE is a multi-stage cryptographic challenge involving: Recovery of a hidden 32-bit seed SHA-256 based key derivation AES-ECB Truncated AES output A 32-bit collision search AES-GCM authenticated decryption Known-plaintext analysis XOR keystream recovery The challenge does not require breaking AES or SHA-256 directly. Instead, several weaknesses in the cryptographic construction can be chained together to recover the final flag.

## Concept

Challenge: PANCAKE Category: Cryptography Status: Solved PANCAKE is a multi-stage cryptographic challenge involving: Recovery of a hidden 32-bit seed SHA-256 based key derivation AES-ECB Truncated AES output A 32-bit collision search AES-GCM authenticated decryption Known-plaintext analysis XOR keystream recovery The challenge does not require breaking AES or SHA-256 directly. Instead, several weaknesses in the cryptographic construction can be chained together to recover the final flag.

## Objective

Reproduce the documented solution for PANCAKE and recover the flag.

## Prerequisites

- Install: python3 -m pip install pycryptodome

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge Files
- brute_seed.c
- search.c
- Small secret space

## Tools

python, file, openssl

## Phases

### analysis: Challenge Files

The challenge provides a JSON file containing the encrypted challenge parameters: The important fields are:

**Expected:** Pancake/
└── challenge.json
...
a      → SHA-256 seed hint
n[0]   → first nonce
n[1]   → second nonce
z.c    → AES-GCM ciphertext
z.t    → AES-GCM authentication tag
y.c    → final flag ciphertext

### analysis: `brute_seed.c`

Optimized multithreaded SHA-256 brute-force implementation. Purpose:

**Expected:** 2^32 seed search

### analysis: `search.c`

Optimized multithreaded AES-ECB collision search. Purpose:

**Expected:** 2^32 truncated-output collision search

### analysis: Small secret space

The seed is only 32 bits: making exhaustive search possible.

**Expected:** 2^32

### analysis: Truncated AES output

Only 96 of the 128 AES output bits are compared. The remaining 32 bits create a practical collision search:

**Expected:** 2^32

### exploitation: Known-plaintext keystream recovery

A ciphertext corresponding to zero plaintext directly exposes the XOR keystream:

**Expected:** C XOR 0 = C

### analysis: Conclusion

PANCAKE is a good example of a cryptographic challenge where the individual primitives are not necessarily broken. The exploitation comes from chaining multiple weaknesses: The central lesson is that cryptographic security depends on the entire construction, not simply on whether AES and SHA-256 are individually considered secure.

**Expected:** 32-bit seed
    ↓
brute force
    ↓
K1
    ↓
truncated AES-ECB
    ↓
32-bit collision
    ↓
alternative nonce
    ↓
AES-GCM ticket
    ↓
known plaintext
    ↓
keystream recovery
    ↓
XOR
    ↓
FLAG

## Lessons Learned

- Strong primitives do not guarantee a secure protocol.
- Truncating cryptographic outputs can drastically reduce collision resistance.
- Small secret spaces should never be relied upon for security.
- Known plaintext can become dangerous when XOR-based keystreams are reused.
- Authentication mechanisms such as AES-GCM can confirm recovered values, but they do not repair weaknesses in the surrounding protocol.
- Optimized native implementations can make otherwise expensive exhaustive searches practical.

## Source

- Repository: `amirali-cheraghi-cyber/olympics-ctf-2026-writeups`
- Path: `challenges/PANCAKE/README.md`
- Commit: `891f27238701e2a460b4b94721129c6266120924`
- URL: https://github.com/amirali-cheraghi-cyber/olympics-ctf-2026-writeups/blob/891f27238701e2a460b4b94721129c6266120924/challenges/PANCAKE/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
