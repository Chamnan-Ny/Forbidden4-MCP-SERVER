# 13

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0CCCE6BB9C61BAD3`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Cryptography/13.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Cryptography/13.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** 

## Description

Challenge Name: 13 Category: Cryptography Difficulty: Easy Platform: picoCTF Author: Alex Fulton / Daniel Tunitis Date: *10-01-26*

## Concept

Reproduce the documented solution for 13 and recover the flag.

## Objective

Reproduce the documented solution for 13 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- 1. Identify the encoded string
- 2. Apply ROT13 decoding
- 3. Observe the decoded output
- 🧩 4. Final Flag

## Tools

file

## Phases

### analysis: 1. Identify the encoded string

The challenge provides the following encoded text:

Documented artifact:
<REDACTED_FLAG>

### exploitation: 2. Apply ROT13 decoding

ROT13 decoding can be performed easily using the Unix tr command.

```bash
echo "<REDACTED_FLAG>" | tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

### exploitation: 3. Observe the decoded output

Perform the documented 3. Observe the decoded output step.

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: 🧩  4. Final Flag

Perform the documented 🧩  4. Final Flag step.

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Cryptography/13.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Cryptography/13.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
