# verify

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AFAD9C409225B353`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Forensics/verify.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/verify.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF 2024
**Difficulty:** 

## Description

Challenge Name: Verify Category: Forensics Difficulty: Easy Platform: picoCTF 2024 Author: JEFFERY JOHN Date: 25-02-26

## Concept

Reproduce the documented solution for verify and recover the flag.

## Objective

Reproduce the documented solution for verify and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- 3.1 SSH Into the Instance
- 3.2 List Available Files
- 3.3 Find the File Matching the SHA-256 Checksum
- 3.4 Decrypt the Verified File

## Tools

file, john, openssl

## Phases

### analysis: 3.1 SSH Into the Instance

Perform the documented 3.1 SSH Into the Instance step.

```bash
ssh -p 51376 ctf-player@rhea.picoctf.net
# Accept the fingerprint with: yes
# Password: <REDACTED_SECRET>
```

### analysis: 3.2 List Available Files

There is a files/ directory containing many candidate files, a checksum.txt, and a decrypt.sh decrypt script.

```bash
ls
```

**Expected:** checksum.txt  decrypt.sh  files

### analysis: 3.3 Find the File Matching the SHA-256 Checksum

Output: The file files/451fd69b is the only one whose hash matches — this is the legitimate flag file.

```bash
sha256sum files/* | grep b09c99c555e2b39a7e97849181e8996bc6a62501f0149c32447d8e65e205d6d2
```

**Expected:** b09c99c555e2b39a7e97849181e8996bc6a62501f0149c32447d8e65e205d6d2  files/451fd69b

### exploitation: 3.4 Decrypt the Verified File

Output:

```bash
./decrypt.sh files/451fd69b
```

### exploitation: 3.4 Decrypt the Verified File (command 2)

Output:

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: 🧩 4. Final Flag

Perform the documented 🧩 4. Final Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Forensics/verify.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/verify.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
