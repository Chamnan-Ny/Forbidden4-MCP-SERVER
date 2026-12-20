# 09-catalogue

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F26E3279941870C4`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: crypto/09-catalogue.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/09-catalogue.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

shelfmark.dll (Windows PE x86-64, built with mingw, stripped of debug info, but with its export table intact: binding_copy, load_key, point_of, shelfmark_of, slip) and shelf.idx — 50,331,648 forty-byte records, 2.01 GB. The master key lived in shelfmark.key, which is not part of the released files, so the DLL neither issues nor validates anything on its own. There is no oracle. Also shipped: catalogue.sealed, verify, description.txt.

## Concept

shelfmark.dll (Windows PE x86-64, built with mingw, stripped of debug info, but with its export table intact: binding_copy, load_key, point_of, shelfmark_of, slip) and shelf.idx — 50,331,648 forty-byte records, 2.01 GB. The master key lived in shelfmark.key, which is not part of the released files, so the DLL neither issues nor validates anything on its own. There is no oracle. Also shipped: catalogue.sealed, verify, description.txt.

## Objective

Reproduce the documented solution for 09-catalogue and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The mechanism
- The break

## Phases

### analysis: The mechanism

Shelfmarks are a format-preserving encryption of the accession number over the decimal domain [0, 10^12): F1 and F3 are 2^21-entry tables; F2 is 2^19 entries. All three are expanded from the absent key, so there's no small secret to brute-force and no algebraic structure to attack directly — the tables themselves are the target.

Documented artifact:
point_of(acc) = ((acc*0x0F4243 + 0x0A95B7) mod 10^12)*0x03D091 + 0x02C1A3
                mod 10^12

halves 19 and 21 bits, three rounds, addition modulo the half:
    R1 = L0 + F1[R0]   (mod 2^19)
    L3 = R0 + F2[R1]   (mod 2^21)
    R3 = R1 + F3[L3]   (mod 2^19)
packed out as R3*2^21 + L3, cycle-walked while the result is >= 10^12

### analysis: The break

The unbalanced Feistel halves are the point. Eliminating R1 between rounds one and three gives: F2 drops out of that equation entirely. Every record in the index is one edge of a bipartite graph on (R0, L3) with average degree 24, and the graph is connected — so F1 and F3 come out by propagation from a single free choice. That choice is the translation gauge F1 → F1 + t, F2(r) → F2(r − t), F3 → F3 − t, which leaves the cipher itself unchanged, so any representative in the gauge orbit encrypts co

Documented artifact:
R3 - L0 = F1[R0] + F3[L3]   (mod 2^19)

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `crypto/09-catalogue.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/09-catalogue.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
