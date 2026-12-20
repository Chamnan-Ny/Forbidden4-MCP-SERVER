# extended-license

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BC3498067D528E16`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: reverse/extended-license/writeup/en.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/extended-license/writeup/en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

This reverse-engineering challenge traces staged SIGTRAP shellcode, a cBPF selector, and license-derived AES decryption.

## Concept

The original analysis establishes the copied shellcode, trap stages, and license grammar in the PIE executable. The preserved test license and final flag are available, but the username and extension bytes used for the accepted submission were not retained in the original record.

## Objective

Reproduce the documented solution for extended-license and recover the flag.

## Prerequisites

- The original analysis establishes the copied shellcode, trap stages, and license grammar in the PIE executable. The preserved test license and final flag are available, but the username and extension bytes used for the accepted submission were not retained in the original record.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Core Analysis
- Solution and Reproduction
- Result

## Tools

python, file

## Phases

### analysis: Core Analysis

The username feeds a PRNG and Feistel path to produce the selector value, while the license prefix and username are hashed into the AES key. Once the cBPF-selected payload constraint is satisfied, the embedded ciphertext can be decrypted.

**Expected:** Binary: PIE ELF
Staging: SIGTRAP shellcode
Selector: static cBPF
License grammar: BHLCNS_ || payload || ! || extension
Key: SHA-256(license[:120] + username)
Cipher: AES-ECB

### exploitation: Solution and Reproduction

../solve.py temporarily extracts the executable from challenge/extended-license.tar.zip, analyzes it, and generates plus verifies a license from an explicit username and extension bytes. The accepted submission inputs cannot be restored as defaults from the preserved record, so those arguments must be supplied.

```bash
python solve.py
```

### analysis: Result

The result verified by the original solution was checked against the root flag file.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- The final flag and general decryption procedure are preserved, but unattended reproduction is incomplete without the accepted submission inputs.
- Future records should retain the username, extension bytes, and generated license together.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `reverse/extended-license/writeup/en.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/extended-license/writeup/en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
