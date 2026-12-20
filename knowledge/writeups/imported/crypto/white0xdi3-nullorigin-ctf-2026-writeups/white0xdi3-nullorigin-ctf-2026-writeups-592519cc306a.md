# 06-bindery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3BB957D1B39997C7`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: crypto/06-bindery.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/06-bindery.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

bindery.o — 3,368 bytes, an ELF relocatable with no entry point and four unresolved externs (idx_alloc, idx_emit, idx_fault, idx_slack). Linking it requires supplying those four symbols yourself; stub them and it links and runs, which gives you a local oracle. Nothing shipped does that for you — there is no encryptor, no reference implementation, and no oracle out of the box. index.sealed — 345,454 records of exactly 110 bytes each, 38.0 MB. Supporting files: slips.txt, bindery.sealed, verify, description.txt (story and flag format, no hints).

## Concept

bindery.o — 3,368 bytes, an ELF relocatable with no entry point and four unresolved externs (idx_alloc, idx_emit, idx_fault, idx_slack). Linking it requires supplying those four symbols yourself; stub them and it links and runs, which gives you a local oracle. Nothing shipped does that for you — there is no encryptor, no reference implementation, and no oracle out of the box. index.sealed — 345,454 records of exactly 110 bytes each, 38.0 MB. Supporting files: slips.txt, bindery.sealed, verify, description.txt (story and flag format, no hints).

## Objective

Reproduce the documented solution for 06-bindery and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The encoding is the hardening

## Tools

file

## Phases

### analysis: The encoding is the hardening

An entry is 512 cells written as one integer, with cell 0 most significant, so x lies in [0, 3^512) — 812 bits. pack writes it into 110 bytes, and then idx_slack tops it up: 256^110 is 880 bits, so u has a 68-bit range and the statistical distance from uniform is below 2^-67. Measured on the built artifact: the leading byte takes all 256 values, whole-file byte entropy is 8.00000, and the per-offset chi-squared at offsets 0–3 is 265 / 233 / 240 / 305 against 255 degrees of freedom — flat. This m

Documented artifact:
y = x + u * 3^512,   u uniform in [0, floor(256^110 / 3^512))

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `crypto/06-bindery.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/06-bindery.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
