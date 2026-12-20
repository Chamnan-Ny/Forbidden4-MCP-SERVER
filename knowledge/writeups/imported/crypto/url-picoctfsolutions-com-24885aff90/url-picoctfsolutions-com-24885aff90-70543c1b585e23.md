# Guess My Cheese (Part 2) picoCTF 2025 Solution - picoctf 2025 guess my cheese part 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9D8E3B99F2A4F4C5`
> Repository: url/picoctfsolutions-com-24885aff90
> Original path: https://picoctfsolutions.com/picoctf-2025-guess-my-cheese-part-2
> Source: https://picoctfsolutions.com/picoctf-2025-guess-my-cheese-part-2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Part 2 replaces the Affine cipher from Guess My Cheese Part 1 with SHA-256 hashing plus a weak salt. The service gives you a hash and you must find the cheese name and 1-byte salt that produce it.

## Concept

Part 2 replaces the Affine cipher from Guess My Cheese Part 1 with SHA-256 hashing plus a weak salt. The service gives you a hash and you must find the cheese name and 1-byte salt that produce it.

## Objective

Apply the documented picoctf 2025 guess my cheese part 2 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 2 replaces the Affine cipher from Guess My Cheese Part 1 with SHA-256 hashing plus a weak salt. The service gives you a hash and you must find the cheese name and 1-byte salt
- picoctf 2025 guess my cheese part 2

## Tools

netcat, file

## Phases

### analysis: Recognize picoctf 2025 guess my cheese part 2

Part 2 replaces the Affine cipher from Guess My Cheese Part 1 with SHA-256 hashing plus a weak salt. The service gives you a hash and you must find the cheese name and 1-byte salt that produce it.

### exploitation: picoctf 2025 guess my cheese part 2

Apply the documented picoctf 2025 guess my cheese part 2 technique with challenge-specific parameters and inspect the result.

```bash
nc
 verbal-sleep.picoctf.net
```

### analysis: picoctf 2025 guess my cheese part 2 (implementation 2)

Apply the documented picoctf 2025 guess my cheese part 2 technique with challenge-specific parameters and inspect the result.

**Expected:** wc
 -l
 cheeses.txt
   # confirm wordlist downloaded; expect a few hundred lines

### analysis: picoctf 2025 guess my cheese part 2 (implementation 3)

Apply the documented picoctf 2025 guess my cheese part 2 technique with challenge-specific parameters and inspect the result.

**Expected:** head
 cheeses.txt

## Source

- Repository: `url/picoctfsolutions-com-24885aff90`
- Path: `https://picoctfsolutions.com/picoctf-2025-guess-my-cheese-part-2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-guess-my-cheese-part-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
