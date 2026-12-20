# Bigram Times

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2AD7EF190FDB794C`
> Repository: patorsiang/ctf-writeups
> Original path: events/2025/la-ctf/crypto/bigram-times/README.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/events/2025/la-ctf/crypto/bigram-times/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** LA CTF 2025
**Difficulty:** 

## Description

chall.py encrypts the flag two characters at a time. Each plaintext bigram (a, b) — read as positions 1..66 in a fixed 66-character alphabet — is mapped to: The file hands you the actual encrypted flag as a comment, plus a taunt and two extra strings:

## Concept

chall.py encrypts the flag two characters at a time. Each plaintext bigram (a, b) — read as positions 1..66 in a fixed 66-character alphabet — is mapped to: The file hands you the actual encrypted flag as a comment, plus a taunt and two extra strings:

## Objective

Reproduce the documented solution for Bigram Times and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Problem Summary
- Problem Summary (command 2)
- Key Idea

## Tools

python, strings, file, sage

## Phases

### analysis: Problem Summary

chall.py encrypts the flag two characters at a time. Each plaintext bigram (a, b) — read as positions 1..66 in a fixed 66-character alphabet — is mapped to: The file hands you the actual encrypted flag as a comment, plus a taunt and two extra strings:

Documented artifact:
shift = (a * b) % 67
a'    = (a * shift) % 67
b'    = (b * shift) % 67

### analysis: Problem Summary (command 2)

chall.py encrypts the flag two characters at a time. Each plaintext bigram (a, b) — read as positions 1..66 in a fixed 66-character alphabet — is mapped to: The file hands you the actual encrypted flag as a comment, plus a taunt and two extra strings:

```python
shifted_flag       = "jlT84CKOAhxvdrPQWlWT6cEVD78z5QREBINSsU50FMhv662W"
# ...it's not injective you say? Ok fine, I'll give you a hint.
not_the_flag       = "mCtRNrPw_Ay9mytTR7ZpLJtrflqLS0BLpthi~2LgUY9cii7w"
also_not_the_flag  = "PKRcu0l}D823P2R8c~<REDACTED_FLAG>kpR77iU"
```

### analysis: Key Idea

The cipher is a cubic map on the multiplicative group mod 67, and cubing there is 3-to-1. 67 is prime and the 66-character alphabet maps exactly onto the 66 nonzero residues mod 67 — i.e. the group (Z/67Z)*, which is cyclic of order 66. Writing the encryption as a' = a^2*b, b' = a*b^2: So recovering a preimage means taking a cube root mod 67. Since gcd(3, 66) = 3, the cubing map on this group is exactly 3-to-1 (not 1-to-1, not 6-to-1) — every ciphertext bigram has precisely three valid plaintext

Documented artifact:
a' * b' = a^3 * b^3 = (a*b)^3   (mod 67)

## Lessons Learned

- "Not injective" is a precise, checkable claim, not a vibe. Once the
- Per-position ambiguity is not the same problem as global ambiguity.
- A precomputed reverse table beats brute-forcing every ciphertext
- Verify by reconstruction, not by "it looks like a flag." The
- Test the disambiguation oracle before trusting it, including the

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `events/2025/la-ctf/crypto/bigram-times/README.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/events/2025/la-ctf/crypto/bigram-times/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
