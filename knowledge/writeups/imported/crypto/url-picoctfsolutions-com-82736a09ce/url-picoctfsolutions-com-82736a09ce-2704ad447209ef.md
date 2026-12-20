# UnforgottenBits picoCTF 2023 Solution - picoctf 2023 unforgottenbits

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5FF2247D58E9B4D1`
> Repository: url/picoctfsolutions-com-82736a09ce
> Original path: https://picoctfsolutions.com/picoctf-2023-unforgottenbits
> Source: https://picoctfsolutions.com/picoctf-2023-unforgottenbits
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A forensic disk image contains IRC logs, gallery BMPs, notes, and deleted emails. Follow the breadcrumbs through steghide, a cracked password derived from League of Legends champions, slack-space analysis, and two rounds of AES decryption to reach the flag.

## Concept

A forensic disk image contains IRC logs, gallery BMPs, notes, and deleted emails. Follow the breadcrumbs through steghide, a cracked password derived from League of Legends champions, slack-space analysis, and two rounds of AES decryption to reach the flag.

## Objective

Apply the documented picoctf 2023 unforgottenbits technique when a challenge shows the same pattern.

## Prerequisites

- Password Steg (Encrypt & Decrypt)Password-protect a message with AES-GCM and PBKDF2-derived keys. Encode produces a base64 ciphertext you can hide in any carrier; decode recovers the original with the same password. Runs entirely in the browser.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A forensic disk image contains IRC logs, gallery BMPs, notes, and deleted emails. Follow the breadcrumbs through steghide, a cracked password derived from League of Legends champio
- picoctf 2023 unforgottenbits

## Tools

wget, file, steghide, autopsy

## Phases

### analysis: Recognize picoctf 2023 unforgottenbits

A forensic disk image contains IRC logs, gallery BMPs, notes, and deleted emails. Follow the breadcrumbs through steghide, a cracked password derived from League of Legends champions, slack-space analysis, and two rounds of AES decryption to reach the flag.

### exploitation: picoctf 2023 unforgottenbits

Apply the documented picoctf 2023 unforgottenbits technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://artifacts.picoctf.net/c/485/disk.flag.img.gz
```

### analysis: picoctf 2023 unforgottenbits (implementation 2)

Apply the documented picoctf 2023 unforgottenbits technique with challenge-specific parameters and inspect the result.

**Expected:** gunzip
 disk.flag.img.gz

### analysis: picoctf 2023 unforgottenbits (implementation 3)

Apply the documented picoctf 2023 unforgottenbits technique with challenge-specific parameters and inspect the result.

```bash
sudo
 autopsy
```

## Source

- Repository: `url/picoctfsolutions-com-82736a09ce`
- Path: `https://picoctfsolutions.com/picoctf-2023-unforgottenbits`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-unforgottenbits

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
