# Zanzibar Whisper

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-13C32C0E8D829E44`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: steg/Zanzibar Whisper/Zanzibar Whisper.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/steg/Zanzibar%20Whisper/Zanzibar%20Whisper.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

1. EXIF data, strings and binwalk show nothing interesting (see artifacts/exiftool.txt). 2. A JPEG "whisper" suggests steghide. steghide info with an empty passphrase already lists the payload: embedded file "zanzibar_flag2.txt": size 28 bytes, encrypted rijndael-128 cbc, compressed 3. Extract it: steghide extract -sf zanzibar_whisper.jpg -p "" cat zanzibar_flag2.txt # <REDACTED_FLAG> The data is "encrypted", but the passphrase is the empty string, so trying -p "" first is all it takes.

## Concept

1. EXIF data, strings and binwalk show nothing interesting (see artifacts/exiftool.txt). 2. A JPEG "whisper" suggests steghide. steghide info with an empty passphrase already lists the payload: embedded file "zanzibar_flag2.txt": size 28 bytes, encrypted rijndael-128 cbc, compressed 3. Extract it: steghide extract -sf zanzibar_whisper.jpg -p "" cat zanzibar_flag2.txt # <REDACTED_FLAG> The data is "encrypted", but the passphrase is the empty string, so trying -p "" first is all it takes.

## Objective

Reproduce the documented solution for Zanzibar Whisper and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file, binwalk, exiftool, steghide

## Phases

### exploitation: Solution

1. EXIF data, strings and binwalk show nothing interesting (see artifacts/exiftool.txt). 2. A JPEG "whisper" suggests steghide. steghide info with an empty passphrase already lists the payload: embedded file "zanzibar_flag2.txt": size 28 bytes, encrypted rijndael-128 cbc, compressed 3. Extract it: steghide extract -sf zanzibar_whisper.jpg -p "" cat zanzibar_flag2.txt # <REDACTED_FLAG> The data is "encrypted", but the passphrase is the empty string, so trying -p "" first is all it tak

**Expected:** show nothing interesting (see artifacts/exiftool.

**Fallback:** IF data, strings and binwalk show nothing interesting (see artifacts/exiftool.

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `steg/Zanzibar Whisper/Zanzibar Whisper.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/steg/Zanzibar%20Whisper/Zanzibar%20Whisper.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
