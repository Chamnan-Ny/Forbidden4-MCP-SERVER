# CTF Crypto - Modern Cipher Attacks - SHA-1 Chosen-Prefix Collision for PDF Signature Forgery (DEF CON Quals 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DE6F5E4529CE1A25`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#sha-1-chosen-prefix-collision-for-pdf-signature-forgery-def-con-quals-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(EmojiVote): Server extracts commands from an uploaded PDF via OCR, then signs the OCR'd byte-string as sha1(data) and attaches the signature. Use a shattered-style SHA-1 chosen-prefix collision to produce two PDFs that OCR to different commands but share the same SHA-1 digest.

## Concept

Apply the documented SHA-1 Chosen-Prefix Collision for PDF Signature Forgery (DEF CON Quals 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented SHA-1 Chosen-Prefix Collision for PDF Signature Forgery (DEF CON Quals 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (EmojiVote): Server extracts commands from an uploaded PDF via OCR, then signs the OCR'd byte-string as sha1(data) and attaches the signature. Use a shattered-style SHA-1 chosen-pr
- SHA-1 Chosen-Prefix Collision for PDF Signature Forgery (DEF CON Quals 2018)

## Phases

### analysis: Recognize SHA-1 Chosen-Prefix Collision for PDF Signature Forgery (DEF CON Quals 2018)

(EmojiVote): Server extracts commands from an uploaded PDF via OCR, then signs the OCR'd byte-string as sha1(data) and attaches the signature. Use a shattered-style SHA-1 chosen-prefix collision to produce two PDFs that OCR to different commands but share the same SHA-1 digest.

### exploitation: SHA-1 Chosen-Prefix Collision for PDF Signature Forgery (DEF CON Quals 2018)

Apply the documented sha-1 chosen-prefix collision for pdf signature forgery (def con quals 2018) technique with challenge-specific parameters and inspect the result.

```bash
# Build the two colliding PDFs (cpc = chosen-prefix collision tool)
./cpc prefix_A prefix_B collision_A.pdf collision_B.pdf
sha1sum collision_A.pdf collision_B.pdf  # identical
# Upload A, capture signature, replay on B
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers.md#sha-1-chosen-prefix-collision-for-pdf-signature-forgery-def-con-quals-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
