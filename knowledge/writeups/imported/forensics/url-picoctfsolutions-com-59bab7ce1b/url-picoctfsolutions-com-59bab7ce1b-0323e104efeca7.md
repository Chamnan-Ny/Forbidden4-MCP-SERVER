# Bitlocker-1 picoCTF 2025 Solution - picoctf 2025 bitlocker 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8582AEA78FB80080`
> Repository: url/picoctfsolutions-com-59bab7ce1b
> Original path: https://picoctfsolutions.com/picoctf-2025-bitlocker-1
> Source: https://picoctfsolutions.com/picoctf-2025-bitlocker-1
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A BitLocker-encrypted drive image uses a weak password. Extract the BitLocker hashes, crack them with a wordlist, then mount the unlocked volume to read flag.txt.

## Concept

A BitLocker-encrypted drive image uses a weak password. Extract the BitLocker hashes, crack them with a wordlist, then mount the unlocked volume to read flag.txt.

## Objective

Apply the documented picoctf 2025 bitlocker 1 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A BitLocker-encrypted drive image uses a weak password. Extract the BitLocker hashes, crack them with a wordlist, then mount the unlocked volume to read flag.txt.
- picoctf 2025 bitlocker 1

## Tools

file, hashcat, john

## Phases

### analysis: Recognize picoctf 2025 bitlocker 1

A BitLocker-encrypted drive image uses a weak password. Extract the BitLocker hashes, crack them with a wordlist, then mount the unlocked volume to read flag.txt.

### exploitation: picoctf 2025 bitlocker 1

Apply the documented picoctf 2025 bitlocker 1 technique with challenge-specific parameters and inspect the result.

**Expected:** file
 bitlocker-1.dd

### analysis: picoctf 2025 bitlocker 1 (implementation 2)

Apply the documented picoctf 2025 bitlocker 1 technique with challenge-specific parameters and inspect the result.

**Expected:** bitlocker2john
 -i
 bitlocker-1.dd
 >
 hashes.txt
   # or: /opt/john/run/bitlocker2john -i bitlocker-1.dd > hashes.txt

### analysis: picoctf 2025 bitlocker 1 (implementation 3)

Apply the documented picoctf 2025 bitlocker 1 technique with challenge-specific parameters and inspect the result.

```bash
hashcat
 -m
 22100
 hashes.txt
 /usr/share/wordlists/rockyou.txt
```

## Source

- Repository: `url/picoctfsolutions-com-59bab7ce1b`
- Path: `https://picoctfsolutions.com/picoctf-2025-bitlocker-1`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-bitlocker-1

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
