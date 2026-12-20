# Clandescriptorius — Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-80E6DA09256DAF0B`
> Repository: cyberdune-club/BuckeyeCTF-2025-
> Original path: CRYPTO/Clandescriptorius/clandescriptorius_writeup.md
> Source: https://github.com/cyberdune-club/BuckeyeCTF-2025-/blob/b929bf2efb93f12b38d62827aee4e33b444290df/CRYPTO/Clandescriptorius/clandescriptorius_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** BuckeyeCTF 2025
**Difficulty:** 

## Description

The challenge’s stream construction derives the per‑block keystream from timestamp || block_index as decimal strings without a delimiter. By starting a session with T₀ = −123 (getting the encrypted flag) and later encrypting all‑zero bytes at T₁ = −12 while asking for block indices j(i) = “3” ∥ i, you satisfy so the service emits the very same keystream blocks used for the flag. XOR those keystream blocks with the flag ciphertext blocks, then PKCS#7‑unpad to read the plaintext. The recovered flag is:

## Concept

The per‑block nonce/counter is formed by string concatenation of timestamp and block_index in base‑10, e.g., Because there is no delimiter and no fixed‑width encoding, different (timestamp, block_index) pairs can collide after concatenation. For example: With T₀ = −123 and index i, the label is "-123" + str(i). With T₁ = −12 and index j = int("3" + str(i)), the label is "-12" + "3" + str(i) = "-123" + str(i). Thus the same label drives the same keystream block, i.e., keystream reuse across API calls.

## Objective

Reproduce the documented solution for Clandescriptorius — Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TL;DR
- TL;DR (command 2)
- Vulnerability
- Attack plan (no scripts required)

## Tools

strings

## Phases

### analysis: TL;DR

The challenge’s stream construction derives the per‑block keystream from timestamp || block_index as decimal strings without a delimiter. By starting a session with T₀ = −123 (getting the encrypted flag) and later encrypting all‑zero bytes at T₁ = −12 while asking for block indices j(i) = “3” ∥ i, you satisfy so the service emits the very same keystream blocks used for the flag. XOR those keystream blocks with the flag ciphertext blocks, then PKCS#7‑unpad to read the plaintext. The recovered fla

Documented artifact:
str(T₁) + str(j(i)) == str(T₀) + str(i)

### analysis: TL;DR (command 2)

The challenge’s stream construction derives the per‑block keystream from timestamp || block_index as decimal strings without a delimiter. By starting a session with T₀ = −123 (getting the encrypted flag) and later encrypting all‑zero bytes at T₁ = −12 while asking for block indices j(i) = “3” ∥ i, you satisfy so the service emits the very same keystream blocks used for the flag. XOR those keystream blocks with the flag ciphertext blocks, then PKCS#7‑unpad to read the plaintext. The recovered fla

Documented artifact:
<REDACTED_FLAG>

### analysis: Vulnerability

The per‑block nonce/counter is formed by string concatenation of timestamp and block_index in base‑10, e.g., Because there is no delimiter and no fixed‑width encoding, different (timestamp, block_index) pairs can collide after concatenation. For example: With T₀ = −123 and index i, the label is "-123" + str(i). With T₁ = −12 and index j = int("3" + str(i)), the label is "-12" + "3" + str(i) = "-123" + str(i). Thus the same label drives the same keystream block, i.e., keystream reuse across API c

Documented artifact:
counter_label = str(timestamp) + str(block_index)

### exploitation: Attack plan (no scripts required)

1. Start a session with timestamp = −123 and save the returned encrypted_flag (hex). 2. Count blocks: let nb = ceil(len(encrypted_flag)/16) (the service uses 16‑byte blocks). 3. Request keystream blocks: call /encrypt at timestamp = −12 with a payload of all zeros long enough to cover at least nb blocks. This yields a contiguous run of keystream‑XOR‑zeros = keystream. 4. Select matching blocks: for each flag block i (0‑based), take block j(i) = int("3" + str(i)) from the zero‑encryption output;

Documented artifact:
<REDACTED_FLAG>

**Expected:** returned encrypted_flag (hex).

## Source

- Repository: `cyberdune-club/BuckeyeCTF-2025-`
- Path: `CRYPTO/Clandescriptorius/clandescriptorius_writeup.md`
- Commit: `b929bf2efb93f12b38d62827aee4e33b444290df`
- URL: https://github.com/cyberdune-club/BuckeyeCTF-2025-/blob/b929bf2efb93f12b38d62827aee4e33b444290df/CRYPTO/Clandescriptorius/clandescriptorius_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
