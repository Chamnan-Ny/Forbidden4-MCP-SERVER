# crackme-py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3BF4FB2F09FCACBD`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Reverse Engineering/crackme-py/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Reverse%20Engineering/crackme-py/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

When looking at the contents of the Python file, there are a few things to note: This can be decrypted using the decode_secret method BUT the method is never called. I replaced the call for choose_greatest() on line 34 for decode_secret(bezos_cc_secret) and ran it.

## Concept

When looking at the contents of the Python file, there are a few things to note: This can be decrypted using the decode_secret method BUT the method is never called. I replaced the call for choose_greatest() on line 34 for decode_secret(bezos_cc_secret) and ran it.

## Objective

Reproduce the documented solution for crackme-py and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach

## Tools

python, file

## Phases

### analysis: Approach

When looking at the contents of the Python file, there are a few things to note: This can be decrypted using the decode_secret method BUT the method is never called. I replaced the call for choose_greatest() on line 34 for decode_secret(bezos_cc_secret) and ran it.

```python
# Hiding this really important number in an obscure piece of code is brilliant!
# AND it's encrypted!
# We want our biggest client to know his information is safe with us.
bezos_cc_secret = "A:4@r%uL`M-^M0c0AbcM-MFE055a4ce`eN"
```

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Reverse Engineering/crackme-py/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Reverse%20Engineering/crackme-py/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
