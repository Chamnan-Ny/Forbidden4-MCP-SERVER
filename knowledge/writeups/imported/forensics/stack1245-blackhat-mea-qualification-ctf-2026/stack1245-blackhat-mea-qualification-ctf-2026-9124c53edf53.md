# Qfact

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B5BCD3F88AB1A71B`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: forensics/Qfact/writeup/en.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/forensics/Qfact/writeup/en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

This forensics challenge recovers a malicious HTA and file-decryption material from a Windows Defender quarantine store.

## Concept

The original evidence ZIP is kept immutable while quarantine metadata and resources are parsed. The recovered HTA is never executed; only its strings and cryptographic routine are analyzed statically.

## Objective

Reproduce the documented solution for Qfact and recover the flag.

## Prerequisites

- The original evidence ZIP is kept immutable while quarantine metadata and resources are parsed. The recovered HTA is never executed; only its strings and cryptographic routine are analyzed statically.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Core Analysis
- Solution and Reproduction
- Result

## Tools

python, strings, file

## Phases

### analysis: Core Analysis

The fixed Defender RC4 layer recovers the HTA. Its character-code sequence yields the AES key, host information yields the IV, and decrypting the affected files exposes a Base64 value.

**Expected:** Input: Evidence.zip
Quarantine layer: fixed Microsoft Defender RC4 key
Payload: HTA
File cipher: AES-256-CBC
IV: MD5(computer_name + username)
Recovered encrypted files: 9

### exploitation: Solution and Reproduction

../solve.py reads challenge/Evidence.zip and writes recovered artifacts under output/. On success, standard output contains only the flag.

```bash
python solve.py
```

**Expected:** output/.

### analysis: Result

The result verified by the original solution was checked against the root flag file.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- The evidence is recovered by separating container parsing from cryptographic analysis without executing the payload.
- Preserving source hashes and recovered artifacts makes the path auditable.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `forensics/Qfact/writeup/en.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/forensics/Qfact/writeup/en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
