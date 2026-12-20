# CTF Crypto - Modern Cipher Attacks (Continued) - MD5 Multi-Collision via Fastcol (BackdoorCTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4C565DA479FBCEDA`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#md5-multi-collision-via-fastcol-backdoorctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Forge): Generate 2^k files with identical MD5 hashes by chaining fastcol (Marc Stevens' tool). Each run produces two suffixes (A, B) that when appended yield the same MD5. Chain 3 runs to produce 8 collisions:

## Concept

Apply the documented MD5 Multi-Collision via Fastcol (BackdoorCTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented MD5 Multi-Collision via Fastcol (BackdoorCTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Forge): Generate 2^k files with identical MD5 hashes by chaining fastcol (Marc Stevens' tool). Each run produces two suffixes (A, B) that when appended yield the same MD5. Chain 3
- MD5 Multi-Collision via Fastcol (BackdoorCTF 2016)

## Tools

git

## Phases

### analysis: Recognize MD5 Multi-Collision via Fastcol (BackdoorCTF 2016)

(Forge): Generate 2^k files with identical MD5 hashes by chaining fastcol (Marc Stevens' tool). Each run produces two suffixes (A, B) that when appended yield the same MD5. Chain 3 runs to produce 8 collisions:

### exploitation: MD5 Multi-Collision via Fastcol (BackdoorCTF 2016)

Apply the documented md5 multi-collision via fastcol (backdoorctf 2016) technique with challenge-specific parameters and inspect the result.

**Expected:** [prefix][suffix1A][suffix2A][suffix3A]  \
[prefix][suffix1A][suffix2A][suffix3B]   |
[prefix][suffix1A][suffix2B][suffix3A]   |-- all have same MD5
[prefix][suffix1A][suffix2B][suffix3B]   |
[prefix][suffix1B][suffix2A][suffix3A]   |
[prefix][suffix1B][suffix2B][suffix3B]  /

### analysis: MD5 Multi-Collision via Fastcol (BackdoorCTF 2016) (implementation 2)

Apply the documented md5 multi-collision via fastcol (backdoorctf 2016) technique with challenge-specific parameters and inspect the result.

```bash
# Install: git clone https://github.com/cr-marcstevens/hashclash
# Generate one collision pair (~minutes on modern CPU):
./fastcol -o suffix1A.bin suffix1B.bin < prefix.bin
# Chain: append suffix1A to prefix, run fastcol again for suffix2A/2B, etc.
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#md5-multi-collision-via-fastcol-backdoorctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
