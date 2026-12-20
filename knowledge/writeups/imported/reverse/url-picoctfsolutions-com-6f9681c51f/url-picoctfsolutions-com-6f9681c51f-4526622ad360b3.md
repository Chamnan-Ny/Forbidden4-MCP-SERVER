# patchme.py picoCTF 2022 Solution - picoctf 2022 patchme py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FCCD801A503B83DE`
> Repository: url/picoctfsolutions-com-6f9681c51f
> Original path: https://picoctfsolutions.com/picoctf-2022-patchme-py
> Source: https://picoctfsolutions.com/picoctf-2022-patchme-py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A Python script decrypts flag.txt.enc after checking a password. The password is plainly stored inside the code, so read it out and use it to reveal the flag.

## Concept

A Python script decrypts flag.txt.enc after checking a password. The password is plainly stored inside the code, so read it out and use it to reveal the flag.

## Objective

Apply the documented picoctf 2022 patchme py technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A Python script decrypts flag.txt.enc after checking a password. The password is plainly stored inside the code, so read it out and use it to reveal the flag.
- picoctf 2022 patchme py

## Tools

python

## Phases

### analysis: Recognize picoctf 2022 patchme py

A Python script decrypts flag.txt.enc after checking a password. The password is plainly stored inside the code, so read it out and use it to reveal the flag.

### exploitation: picoctf 2022 patchme py

Apply the documented picoctf 2022 patchme py technique with challenge-specific parameters and inspect the result.

**Expected:** grep
 -n
 -A
 4
 'user_pw =='
 patchme.flag.py

### analysis: picoctf 2022 patchme py (implementation 2)

Apply the documented picoctf 2022 patchme py technique with challenge-specific parameters and inspect the result.

```bash
python3 patchme.flag.py
```

## Source

- Repository: `url/picoctfsolutions-com-6f9681c51f`
- Path: `https://picoctfsolutions.com/picoctf-2022-patchme-py`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-patchme-py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
