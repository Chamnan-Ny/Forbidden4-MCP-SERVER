# interencdec

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7B7989F27F3251A6`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Cryptography/interencdec.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Cryptography/interencdec.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** picoCTF
**Difficulty:** 

## Description

Challenge Name: interencdec Category: Cryptography Difficulty: Easy Platform: picoCTF Author: Ngirimana Schadrack Date: *08-01-26*

## Concept

Reproduce the documented solution for interencdec and recover the flag.

## Objective

Reproduce the documented solution for interencdec and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/5 snippets parsed; none executed.

## Indicators

- 1. View the encoded file
- 1. View the encoded file (command 2)
- 2. Decode Base64 (First Layer)
- 2. Decode Base64 (First Layer) (command 2)

## Tools

python, file

## Phases

### analysis: 1. View the encoded file

Perform the documented 1. View the encoded file step.

```bash
cat enc_flag
```

### analysis: 1. View the encoded file (command 2)

Perform the documented 1. View the encoded file step.

Documented artifact:
YidkM0JxZGtwQlRYdHFhR3g2YUhsZmF6TnFlVGwzWVROclh6ZzJhMnd6TW1zeWZRPT0nCg==

### exploitation: 2. Decode Base64 (First Layer)

The string ends with ==, which strongly indicates Base64 encoding.

```bash
echo "YidkM0JxZGtwQlRYdHFhR3g2YUhsZmF6TnFlVGwzWVROclh6ZzJhMnd6TW1zeWZRPT0nCg==" | base64 -d
```

### exploitation: 2. Decode Base64 (First Layer) (command 2)

The string ends with ==, which strongly indicates Base64 encoding.

Documented artifact:
b'd3BqdkpBTXtqaGx6aHlfazNqeTl3YTNrXzg2a2wzMmsyfQ=='

### exploitation: 3. Decode Base64 (Second Layer)

The output is still Base64-encoded.

```bash
echo "d3BqdkpBTXtqaGx6aHlfazNqeTl3YTNrXzg2a2wzMmsyfQ==" | base64 -d
```

**Expected:** output is still Base64-encoded.

### exploitation: 3. Decode Base64 (Second Layer) (command 2)

The output is still Base64-encoded.

Documented artifact:
<REDACTED_FLAG>

**Expected:** output is still Base64-encoded.

### exploitation: 4. Decode Caesar Cipher (Final Layer)

Only alphabetic characters are shifted while numbers and symbols remain unchanged, indicating a Caesar cipher. A Python script was used to shift characters backward by 7: Exploit script:

```bash
python3 - << 'EOF'
import string

s = "<REDACTED_FLAG>"
out = ""
for c in s:
    if c.isalpha():
        alpha = string.ascii_lowercase if c.islower() else string.ascii_uppercase
        out += alpha[(alpha.index(c) - 7) % 26]
    else:
        out += c
print(out)
EOF
```

### exploitation: 4. Decode Caesar Cipher (Final Layer) (command 2)

Only alphabetic characters are shifted while numbers and symbols remain unchanged, indicating a Caesar cipher. A Python script was used to shift characters backward by 7: Exploit script:

Documented artifact:
<REDACTED_FLAG>

### flag_recovery: 🧩  4. Final Flag

Perform the documented 🧩  4. Final Flag step.

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Cryptography/interencdec.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Cryptography/interencdec.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
