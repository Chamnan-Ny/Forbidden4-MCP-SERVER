# CTF Forensics - Disk Recovery and Extraction Patterns - ZipCrypto Known-Plaintext Cracking via bkcrack (Codegate 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1483C15AAA4B5C86`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#zipcrypto-known-plaintext-cracking-via-bkcrack-codegate-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

ZipCrypto (the legacy PKZIP stream cipher, not AES-256) falls to known-plaintext attacks when you have at least 12 bytes of known plaintext for an encrypted file. pkcrack is the classic tool but often fails on modern archives; bkcrack (https://github.com/kimci86/bkcrack) handles edge cases with partial headers.

## Concept

Apply the documented ZipCrypto Known-Plaintext Cracking via bkcrack (Codegate 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented ZipCrypto Known-Plaintext Cracking via bkcrack (Codegate 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- ZipCrypto (the legacy PKZIP stream cipher, not AES-256) falls to known-plaintext attacks when you have at least 12 bytes of known plaintext for an encrypted file. pkcrack is the cl
- ZipCrypto Known-Plaintext Cracking via bkcrack (Codegate 2019)

## Tools

file

## Phases

### analysis: Recognize ZipCrypto Known-Plaintext Cracking via bkcrack (Codegate 2019)

ZipCrypto (the legacy PKZIP stream cipher, not AES-256) falls to known-plaintext attacks when you have at least 12 bytes of known plaintext for an encrypted file. pkcrack is the classic tool but often fails on modern archives; bkcrack (https://github.com/kimci86/bkcrack) handles edge cases with partial headers.

### exploitation: ZipCrypto Known-Plaintext Cracking via bkcrack (Codegate 2019)

Apply the documented zipcrypto known-plaintext cracking via bkcrack (codegate 2019) technique with challenge-specific parameters and inspect the result.

```bash
# Extract any unencrypted neighbour and its encrypted version
unzip secret.zip unencrypted_known.txt
bkcrack -C secret.zip -c target.txt -p unencrypted_known.txt -P known.zip
# Decrypt the whole archive with the recovered internal state
bkcrack -C secret.zip -k    -d target_decrypted.bin
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#zipcrypto-known-plaintext-cracking-via-bkcrack-codegate-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
