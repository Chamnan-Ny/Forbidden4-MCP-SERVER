# Piece by Piece

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E294A89A0735D7E`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: General Skills/piece_by_piece.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/piece_by_piece.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

After logging in, you will find multiple file parts in your home directory. These parts need to be combined and extracted to reveal the flag.

## Concept

After connecting to the challenge server via SSH: Listing the directory contents shows several file fragments: Reading the instructions file: The instructions explain: The flag is inside a zip archive The archive has been split into multiple parts The zip file is password protected Password provided:

## Objective

Reproduce the documented solution for Piece by Piece and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- Initial Analysis (command 3)
- Exploit

## Tools

file

## Phases

### analysis: Initial Analysis

After connecting to the challenge server via SSH: Listing the directory contents shows several file fragments: Reading the instructions file: The instructions explain: The flag is inside a zip archive The archive has been split into multiple parts The zip file is password protected Password provided:

```bash
ssh ctf-player@dolphin-cove.picoctf.net -p 57426
```

**Expected:** supersecret

### analysis: Initial Analysis (command 2)

After connecting to the challenge server via SSH: Listing the directory contents shows several file fragments: Reading the instructions file: The instructions explain: The flag is inside a zip archive The archive has been split into multiple parts The zip file is password protected Password provided:

```bash
ls
instructions.txt
part_aa
part_ab
part_ac
part_ad
part_ae
```

**Expected:** supersecret

### analysis: Initial Analysis (command 3)

After connecting to the challenge server via SSH: Listing the directory contents shows several file fragments: Reading the instructions file: The instructions explain: The flag is inside a zip archive The archive has been split into multiple parts The zip file is password protected Password provided:

```bash
cat instructions.txt
```

**Expected:** supersecret

### exploitation: Exploit

Reconstruct the zip archive: Extract the archive: When prompted for the password: <REDACTED_SECRET> extraction, read the flag file:

```bash
cat part_* > archive.zip
```

**Expected:** supersecret

### exploitation: Exploit (command 2)

Reconstruct the zip archive: Extract the archive: When prompted for the password: <REDACTED_SECRET> extraction, read the flag file:

```bash
unzip archive.zip
```

**Expected:** supersecret

### exploitation: Exploit (command 3)

Reconstruct the zip archive: Extract the archive: When prompted for the password: <REDACTED_SECRET> extraction, read the flag file:

```bash
cat flag.txt
```

**Expected:** supersecret

## Lessons Learned

- Files can be split into pieces using tools like split
- Linux cat can recombine files quickly
- Password-protected archives are common in CTF challenges

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `General Skills/piece_by_piece.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/piece_by_piece.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
