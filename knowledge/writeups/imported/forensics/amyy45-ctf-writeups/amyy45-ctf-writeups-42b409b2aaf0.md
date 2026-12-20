# hiddenInPlaintext

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-312C8F1E1EB3E5A6`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Forensics/hiddenInPlaintext.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/hiddenInPlaintext.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoMini by CMU-Africa
**Difficulty:** 

## Description

Challenge Name: Hidden in Plainsight Category: Forensics Difficulty: Easy Platform: picoMini by CMU-Africa Author: YAHAYA MEDDY Date: 23-02-26

## Concept

Reproduce the documented solution for hiddenInPlaintext and recover the flag.

## Objective

Reproduce the documented solution for hiddenInPlaintext and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 7/7 snippets parsed; none executed.

## Indicators

- 3.1 Download the Image
- 3.2 Extract Metadata Using exiftool
- 3.3 First Base64 Decode
- 3.3 First Base64 Decode (command 2)

## Tools

wget, strings, file, binwalk, exiftool, steghide, zsteg

## Phases

### analysis: 3.1 Download the Image

Perform the documented 3.1 Download the Image step.

```bash
wget /img.jpg
```

### exfiltration: 3.2 Extract Metadata Using exiftool

The Comment field contains a suspicious Base64 string:

```bash
exiftool img.jpg
```

**Expected:** Comment: c3RlZ2hpZGU6Y0VGNmVuZHZjbVE9

### exploitation: 3.3 First Base64 Decode

Output: This reveals two things — the tool to use (steghide) and another Base64 encoded string (the password).

```bash
echo "c3RlZ2hpZGU6Y0VGNmVuZHZjbVE9" | base64 -d ; echo
```

**Expected:** Output: This reveals two things — the tool to use (steghide) and another Base64 encoded string (the password).

### exploitation: 3.3 First Base64 Decode (command 2)

Output: This reveals two things — the tool to use (steghide) and another Base64 encoded string (the password).

```bash
steghide:cEF6endvcmQ=
```

**Expected:** Output: This reveals two things — the tool to use (steghide) and another Base64 encoded string (the password).

### exploitation: 3.4 Second Base64 Decode

Output: This is the steghide password.

```bash
echo "cEF6endvcmQ=" | base64 -d ; echo
```

**Expected:** pAzzword

### exfiltration: 3.5 Extract Hidden File Using steghide

Output:

```bash
steghide extract -sf img.jpg -p pAzzword
```

**Expected:** wrote extracted data to "flag.txt".

### flag_recovery: 3.6 Read the Flag

Output:

```bash
cat flag.txt
```

### flag_recovery: 3.6 Read the Flag (command 2)

Output:

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: 🧩 4. Final Flag

Perform the documented 🧩 4. Final Flag step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Forensics/hiddenInPlaintext.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Forensics/hiddenInPlaintext.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
