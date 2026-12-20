# Cryptography

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0EB3FCBD8C3665B8`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: crypto/README.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Every stage ships a working reference solver at /solve/solve.py. Each one is self-contained — it only reads the challenge files, reproduces the intended derivation from scratch, and prints the recovered flag. None of them import a private answer key. The challenge files themselves aren't in this repo — download them from the release repo first, then point each solver at the corresponding extracted stage directory. 13-lantern is the exception: it re-invokes stages 06 through 12's own solve.py as subprocesses (that's the whole point of the meta — it re-derives every prior stage's internal secret rather than trusting a stored value). To run it, keep the sibling layout this repo already uses — c

## Concept

Every stage ships a working reference solver at /solve/solve.py. Each one is self-contained — it only reads the challenge files, reproduces the intended derivation from scratch, and prints the recovered flag. None of them import a private answer key. The challenge files themselves aren't in this repo — download them from the release repo first, then point each solver at the corresponding extracted stage directory. 13-lantern is the exception: it re-invokes stages 06 through 12's own solve.py as subprocesses (that's the whole point of the meta — it re-derives every prior stage's internal secret rather than trusting a stored value). To run it, keep the sibling layout this repo already uses — c

## Objective

Reproduce the documented solution for Cryptography and recover the flag.

## Prerequisites

- Install: pip install -r requirements.txt

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Running the solvers
- Running the solvers (command 2)

## Tools

python

## Phases

### exploitation: Running the solvers

Every stage ships a working reference solver at /solve/solve.py. Each one is self-contained — it only reads the challenge files, reproduces the intended derivation from scratch, and prints the recovered flag. None of them import a private answer key. The challenge files themselves aren't in this repo — download them from the release repo first, then point each solver at the corresponding extracted stage directory. 13-lantern is the exception: it re-invokes stages 06 through 12's own solve.py as

```bash
pip install -r requirements.txt
python3 06-bindery/solve/solve.py /path/to/downloaded/06-bindery
```

### exploitation: Running the solvers (command 2)

Every stage ships a working reference solver at /solve/solve.py. Each one is self-contained — it only reads the challenge files, reproduces the intended derivation from scratch, and prints the recovered flag. None of them import a private answer key. The challenge files themselves aren't in this repo — download them from the release repo first, then point each solver at the corresponding extracted stage directory. 13-lantern is the exception: it re-invokes stages 06 through 12's own solve.py as

```bash
python3 13-lantern/solve/solve.py /path/to/downloaded/13-lantern
```

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `crypto/README.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
