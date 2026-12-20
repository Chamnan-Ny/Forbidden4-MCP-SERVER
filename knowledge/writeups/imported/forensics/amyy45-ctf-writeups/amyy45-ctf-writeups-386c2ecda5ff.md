# Disko1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0B9669E977F20E9F`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Forensics/Disko1.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/Disko1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** picoGym Exclusive
**Difficulty:** 

## Description

Challenge Name: DISKO 1 Category: Forensics Difficulty: Easy Platform: picoGym Exclusive Author: DARKRAICG492 Date: 24-02-26

## Concept

Reproduce the documented solution for Disko1 and recover the flag.

## Objective

Reproduce the documented solution for Disko1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- 3.1 Download the Disk Image
- 3.2 Decompress the File
- 3.3 Extract Readable Strings and Search for the Flag
- 3.3 Extract Readable Strings and Search for the Flag (command 2)

## Tools

wget, strings, file, binwalk, foremost, autopsy, sleuthkit

## Phases

### analysis: 3.1 Download the Disk Image

Perform the documented 3.1 Download the Disk Image step.

```bash
wget https://artifacts.picoctf.net/c/537/disko-1.dd.gz
```

### analysis: 3.2 Decompress the File

This produces the raw disk image disko-1.dd.

```bash
gunzip disko-1.dd.gz
```

### flag_recovery: 3.3 Extract Readable Strings and Search for the Flag

Output: The flag was embedded as a plaintext string directly inside the disk image data.

```bash
strings disko-1.dd | grep "picoCTF"
```

**Expected:** Output: The flag was embedded as a plaintext string directly inside the disk image data.

### flag_recovery: 3.3 Extract Readable Strings and Search for the Flag (command 2)

Output: The flag was embedded as a plaintext string directly inside the disk image data.

Documented artifact:
<REDACTED_FLAG>

**Expected:** Output: The flag was embedded as a plaintext string directly inside the disk image data.

### flag_recovery: 🧩 4. Final Flag

Perform the documented 🧩 4. Final Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Forensics/Disko1.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/Disko1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
