# The Curve - Detailed Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-33B4BF562748BCC5`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: crypto/baby-curve/organizer/writeup/WRITEUP.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/crypto/baby-curve/organizer/writeup/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** Unknown
**Difficulty:** 

## Description

Marco Macchetti, *A Novel Related Nonce Attack for ECDSA* (IACR ePrint 2023/305): https://eprint.iacr.org/2023/305 Yiming Gao et al., *Attacking ECDSA with Nonce Leakage by Lattice Sieving* (IACR ePrint 2024/296): https://eprint.iacr.org/2024/296 Jamie Gilchrist et al., *Breaking ECDSA with Two Affinely Related Nonces* (IACR ePrint 2025/705): https://eprint.iacr.org/2025/705

## Concept

Marco Macchetti, *A Novel Related Nonce Attack for ECDSA* (IACR ePrint 2023/305): https://eprint.iacr.org/2023/305 Yiming Gao et al., *Attacking ECDSA with Nonce Leakage by Lattice Sieving* (IACR ePrint 2024/296): https://eprint.iacr.org/2024/296 Jamie Gilchrist et al., *Breaking ECDSA with Two Affinely Related Nonces* (IACR ePrint 2025/705): https://eprint.iacr.org/2025/705

## Objective

Reproduce the documented solution for The Curve - Detailed Writeup and recover the flag.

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

From this folder:

```bash
python3 solve.py --in ../problem/challenge.json --sig-count 11
```

### analysis: Solving Remote Instance

1. Fetch transcript: 2. Solve:

```bash
python3 fetch_instance.py --host {target_ip} --port 5000 --count 11 --out ../problem/challenge.json
```

### analysis: Solving Remote Instance (command 2)

1. Fetch transcript: 2. Solve:

```bash
python3 solve.py --in ../problem/challenge.json --sig-count 11
```

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `crypto/baby-curve/organizer/writeup/WRITEUP.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/crypto/baby-curve/organizer/writeup/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
