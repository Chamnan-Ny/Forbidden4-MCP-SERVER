# Double DES picoCTF 2021 Solution - picoctf 2021 double des

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-002955F24684D035`
> Repository: url/picoctfsolutions-com-07f382c9c7
> Original path: https://picoctfsolutions.com/picoctf-2021-double-des
> Source: https://picoctfsolutions.com/picoctf-2021-double-des
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

I encrypted the flag with a Double DES cipher. Can you decrypt it? Connect to the service to get plaintext-ciphertext pairs, then find the key.

## Concept

I encrypted the flag with a Double DES cipher. Can you decrypt it? Connect to the service to get plaintext-ciphertext pairs, then find the key.

## Objective

Apply the documented picoctf 2021 double des technique when a challenge shows the same pattern.

## Prerequisites

- AES DecryptorDecrypt AES-CBC, AES-GCM, AES-CTR, and AES-ECB ciphertexts with a known key and IV. Hex / base64 / UTF-8 inputs, AES-128/192/256, PKCS#7 padding.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- I encrypted the flag with a Double DES cipher. Can you decrypt it? Connect to the service to get plaintext-ciphertext pairs, then find the key.
- picoctf 2021 double des

## Tools

netcat

## Phases

### analysis: Recognize picoctf 2021 double des

I encrypted the flag with a Double DES cipher. Can you decrypt it? Connect to the service to get plaintext-ciphertext pairs, then find the key.

### exploitation: picoctf 2021 double des

Apply the documented picoctf 2021 double des technique with challenge-specific parameters and inspect the result.

```bash
nc
 mercury.picoctf.net
```

## Source

- Repository: `url/picoctfsolutions-com-07f382c9c7`
- Path: `https://picoctfsolutions.com/picoctf-2021-double-des`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-double-des

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
