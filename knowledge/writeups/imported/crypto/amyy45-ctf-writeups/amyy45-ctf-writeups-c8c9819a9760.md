# theNumbers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-27403404A373FB0F`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Cryptography/theNumbers.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Cryptography/theNumbers.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** 

## Description

Challenge Name: The Numbers Category: Cryptography Difficulty: Easy Platform: picoCTF Author: Danny Date: *10-01-26*

## Concept

Reproduce the documented solution for theNumbers and recover the flag.

## Objective

Reproduce the documented solution for theNumbers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- 3. Extract the numbers from the image
- 4. Identify the cipher
- 4. Identify the cipher (command 2)
- 5. Decode the numbers

## Tools

file

## Phases

### exfiltration: 3. Extract the numbers from the image

The image displayed the following sequence:

Documented artifact:
16 9 3 15 3 20 6 { 20 8 5
14 21 13 2 5 18 19 13 1
19 15 14 }

### analysis: 4. Identify the cipher

The numbers fall between 1 and 26, matching the positions of letters in the English alphabet:

Documented artifact:
1  → A
2  → B
...
26 → Z

### analysis: 4. Identify the cipher (command 2)

The numbers fall between 1 and 26, matching the positions of letters in the English alphabet:

Documented artifact:
<REDACTED_FLAG>

### exploitation: 5. Decode the numbers

Each number was converted to its corresponding letter:

Documented artifact:
16 → P
9  → I
3  → C
15 → O
3  → C
20 → T
6  → F

### exploitation: 5. Decode the numbers (command 2)

Each number was converted to its corresponding letter:

Documented artifact:
20 → T
8  → H
5  → E

### exploitation: 5. Decode the numbers (command 3)

Each number was converted to its corresponding letter:

Documented artifact:
14 → N
21 → U
13 → M
2  → B
5  → E
18 → R
19 → S
13 → M
1  → A

### flag_recovery: 🧩  4. Final Flag

Perform the documented 🧩  4. Final Flag step.

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Cryptography/theNumbers.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Cryptography/theNumbers.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
