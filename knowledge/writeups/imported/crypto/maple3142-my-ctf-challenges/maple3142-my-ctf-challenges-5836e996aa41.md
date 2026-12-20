# MatProd

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B8351C7FDAC515C`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2024/MatProd/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202024/MatProd/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** HITCON CTF 2024
**Difficulty:** 

## Description

A zero-day challenge for a crypto paper?!

## Concept

A zero-day challenge for a crypto paper?!

## Objective

Reproduce the documented solution for MatProd and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Get Flag

## Tools

python, sage

## Phases

### flag_recovery: Get Flag

Just run both solver to get the plaintext for both challenge, and execute: to decrypt the flag. See solve.py.

```bash
python solve.py
```

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2024/MatProd/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202024/MatProd/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
