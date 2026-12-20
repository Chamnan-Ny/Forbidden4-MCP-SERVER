# writeups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FEAE568516E0AE3D`
> Repository: umair-aziz025/CTF_WRITEUPS
> Original path: Ramadan CTF 2026/writeups/zippy_writeup.md
> Source: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/Ramadan%20CTF%202026/writeups/zippy_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Ramadan CTF 2026
**Difficulty:** 

## Description

﻿# Zippy Category: Forensics Points: 75 Difficulty: Easy Author: VBD

## Concept

The challenge provides a small RAR archive (357 bytes). Examining the hex dump reveals interesting structure: Key observations: STM marker indicates an NTFS Alternate Data Stream in RAR5 format Stream name: :forgotpassword The RAR contains locked_files.zip

## Objective

Reproduce the documented solution for writeups and recover the flag.

## Prerequisites

- 7-Zip for extraction with ADS support PowerShell Get-Item -Stream and Get-Content -Stream for ADS access xxd/Format-Hex for hex analysis

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Initial Analysis
- Step 2: Extracting the RAR
- Step 3: Finding the ZIP Password
- Step 4: Reading the Alternate Data Stream

## Tools

file

## Phases

### analysis: Step 1: Initial Analysis

The challenge provides a small RAR archive (357 bytes). Examining the hex dump reveals interesting structure: Key observations: STM marker indicates an NTFS Alternate Data Stream in RAR5 format Stream name: :forgotpassword The RAR contains locked_files.zip

**Expected:** 00000120: 00 03 53 54 4D 10 07 3A 66 6F 72 67 6F 74 70 61  ..STM..:forgotpa
00000130: 73 73 77 6F 72 64 C4 BA 24 44 03 23 F8 40 42 52  sswordÃ„Âº$D.#Ã¸@BR

### exfiltration: Step 2: Extracting the RAR

The hint "dont keep the lock and key at the same place" suggests the password is hidden somewhere in the archive itself. Trying forgotpassword as the RAR password: <REDACTED_SECRET> Extracts locked_files.zip which is AES-256 encrypted.

```bash
7z x -pforgotpassword locked_files.rar
```

### analysis: Step 3: Finding the ZIP Password

The key insight comes from the hint "How much data is lost during compression?" ZIP uses lossless Deflate compression - no data is lost in the compressed content But RAR on NTFS can store Alternate Data Streams (ADS), which are invisible in normal extraction on Linux Extracting on Windows with 7-Zip shows:

**Expected:** Alternate Streams: 1
Alternate Streams Size: 32

### analysis: Step 4: Reading the Alternate Data Stream

On Windows, checking the NTFS streams: Output: Reading the hidden stream: Output:

```bash
Get-Item locked_files.zip -Stream *
```

**Expected:** 8d364896e034aabe3fc9fd2e05fb1cbe

### analysis: Step 4: Reading the Alternate Data Stream (command 2)

On Windows, checking the NTFS streams: Output: Reading the hidden stream: Output:

Documented artifact:
Stream         Length
------         ------
:$DATA            203
forgotpassword     32

**Expected:** 8d364896e034aabe3fc9fd2e05fb1cbe

### analysis: Step 4: Reading the Alternate Data Stream (command 3)

On Windows, checking the NTFS streams: Output: Reading the hidden stream: Output:

```bash
Get-Content -Path locked_files.zip -Stream forgotpassword
```

**Expected:** 8d364896e034aabe3fc9fd2e05fb1cbe

### exfiltration: Step 5: Final Extraction

Using the discovered password: <REDACTED_SECRET> <REDACTED_FLAG>

```bash
7z x -p8d364896e034aabe3fc9fd2e05fb1cbe locked_files.zip
```

## Lessons Learned

- RAR5 format can store NTFS Alternate Data Streams 2.
- ADS are invisible when extracting on Linux or non-NTFS filesystems 3.
- The hint "lock and key at the same place" = password stored in the same archive as an ADS 4.
- "Data lost during compression" = nothing is lost in the main content, but ADS data is "lost" on non-Windows extraction 5.
- Always extract RAR archives on Windows/NTFS when dealing with potential ADS

## Source

- Repository: `umair-aziz025/CTF_WRITEUPS`
- Path: `Ramadan CTF 2026/writeups/zippy_writeup.md`
- Commit: `6146a7dc24011d0b95b3d937eafbe2cd343c24d8`
- URL: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/Ramadan%20CTF%202026/writeups/zippy_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
