# hashcrack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9989CDCA02C60C4B`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Cryptography/hashcrack.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Cryptography/hashcrack.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** picoCTF
**Difficulty:** 

## Description

Challenge Name: hashcrack Category: Cryptography Difficulty: Easy Platform: picoCTF Author: Nana Ama Atombo-Sackey Date: *08-01-26*

## Concept

Reproduce the documented solution for hashcrack and recover the flag.

## Objective

Reproduce the documented solution for hashcrack and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/3 snippets parsed; none executed.

## Indicators

- 1. Connect to the challenge instance
- 2. Crack Hash #1
- 3. Crack Hash #2
- 3. Crack Hash #2 (command 2)

## Tools

netcat, hashcat

## Phases

### analysis: 1. Connect to the challenge instance

Perform the documented 1. Connect to the challenge instance step.

```bash
nc verbal-sleep.picoctf.net 53485
```

### analysis: 2. Crack Hash #1

Identified as MD5 Cracking revealed the password:

<REDACTED_SECRET> artifact:
password123

**Expected:** 482c811da5d5b4bc6d497ffa98491e38

### analysis: 3. Crack Hash #2

Identified as SHA-1 Using a small wordlist and local verification:

```bash
echo -n "letmein" | sha1sum
```

**Expected:** b7a875fc1ea228b9061041b7cec4bd3c52ab3ce3

### analysis: 3. Crack Hash #2 (command 2)

Identified as SHA-1 Using a small wordlist and local verification:

Documented artifact:
letmein

**Expected:** b7a875fc1ea228b9061041b7cec4bd3c52ab3ce3

### analysis: 4. Crack Hash #3

Identified as SHA-256 The password was not found in basic wordlists, so an external hash database was used to crack the hash. Recovered password:

<REDACTED_SECRET> artifact:
qwerty098

**Expected:** 916e8c4f79b25028c9e467f1eb8eee6d6bbdff965f9928310ad30a8d88697745

### flag_recovery: 🧩  4. Final Flag

Perform the documented 🧩  4. Final Flag step.

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Cryptography/hashcrack.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Cryptography/hashcrack.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
