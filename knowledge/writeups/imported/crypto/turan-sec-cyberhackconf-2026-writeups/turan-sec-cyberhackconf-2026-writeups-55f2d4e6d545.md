# Baby Curve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-23C5EE6CF1839286`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: crypto/baby-curve/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/crypto/baby-curve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** Unknown
**Difficulty:** 

## Description

Our baby curve had one job — protect the flag. The encryption scheme uses elliptic curve signatures. You are given a set of signatures and the encrypted flag. The signing oracle lets you query additional signatures (up to 64), with the same secret key and a biased nonce.

## Concept

Our baby curve had one job — protect the flag. The encryption scheme uses elliptic curve signatures. You are given a set of signatures and the encrypted flag. The signing oracle lets you query additional signatures (up to 64), with the same secret key and a biased nonce.

## Objective

Reproduce the documented solution for Baby Curve and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solving Static File
- Solving Remote Instance
- Solving Remote Instance (command 2)

## Tools

python, file, sage

## Phases

### analysis: Solving Static File

From the organizer/writeup/ folder:

```bash
python3 solve.py --in ../problem/challenge.json --sig-count 11
```

### analysis: Solving Remote Instance

1. Fetch transcript: 2. Solve:

```bash
python3 fetch_instance.py --host  --port 5000 --count 11 --out challenge.json
```

### analysis: Solving Remote Instance (command 2)

1. Fetch transcript: 2. Solve:

```bash
python3 solve.py --in challenge.json --sig-count 11
```

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `crypto/baby-curve/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/crypto/baby-curve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
