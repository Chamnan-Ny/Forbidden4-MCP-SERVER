# FENCE

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51B34C6D62FE046D`
> Repository: amirali-cheraghi-cyber/olympics-ctf-2026-writeups
> Original path: challenges/fence/README.md
> Source: https://github.com/amirali-cheraghi-cyber/olympics-ctf-2026-writeups/blob/891f27238701e2a460b4b94721129c6266120924/challenges/fence/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

FENCE is a lattice-based cryptography challenge built around polynomial arithmetic in a negacyclic ring. The challenge exposes several public polynomials derived from small secret polynomials. Although the cryptographic construction uses SHA3-256, SHAKE-256 and HMAC-SHA256, none of these primitives need to be broken directly. The critical weakness is the structure of the secret polynomials: This makes the secret pair unusually short when represented as a lattice vector. The attack therefore consists of recovering the secret polynomials using lattice reduction and then reproducing the challenge's key derivation and decryption process. The complete attack chain is:

## Concept

FENCE is a lattice-based cryptography challenge built around polynomial arithmetic in a negacyclic ring. The challenge exposes several public polynomials derived from small secret polynomials. Although the cryptographic construction uses SHA3-256, SHAKE-256 and HMAC-SHA256, none of these primitives need to be broken directly. The critical weakness is the structure of the secret polynomials: This makes the secret pair unusually short when represented as a lattice vector. The attack therefore consists of recovering the secret polynomials using lattice reduction and then reproducing the challenge's key derivation and decryption process. The complete attack chain is:

## Objective

Reproduce the documented solution for FENCE and recover the flag.

## Prerequisites

- The solver requires: The remaining modules are part of Python's standard library: Activate it: Verify Python: Upgrade pip: Install fpylll: Verify the installation: Expected: Install: python3 -m pip install --upgrade pip; python3 -m pip install fpylll

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Overview
- Requirements
- 19.1 Enter the Challenge Directory
- 19.1 Enter the Challenge Directory (command 2)

## Tools

python, fpylll

## Phases

### analysis: 1. Overview

FENCE is a lattice-based cryptography challenge built around polynomial arithmetic in a negacyclic ring. The challenge exposes several public polynomials derived from small secret polynomials. Although the cryptographic construction uses SHA3-256, SHAKE-256 and HMAC-SHA256, none of these primitives need to be broken directly. The critical weakness is the structure of the secret polynomials: This makes the secret pair unusually short when represented as a lattice vector. The attack therefore cons

**Expected:** coefficients ∈ {-1, 0, +1}
weight = 80
...
Public polynomial H
        │
        ▼
Negacyclic multiplication matrix
        │
        ▼
NTRU-style lattice
        │
        ▼
LLL reduction
        │
        ▼
BKZ reduction if necessary
        │
        ▼
Recover secret (a, b)
        │
        ▼
Verify a · H = b
        │
        ▼
Derive SHA3-256 key
        │
        ▼
Verify HMAC-SHA256
        │
        ▼
Generate SHAKE-256 keystream
        │
        ▼
Decrypt five ciphertexts
        │
        ▼
M0 ⊕ M1 ⊕ M2 ⊕ M3 ⊕ M4
        │
        ▼
      FLAG

### analysis: Requirements

The solver requires: The remaining modules are part of Python's standard library:

**Expected:** Python 3
fpylll
...
json
time
hashlib
hmac
sys

### analysis: 19.1 Enter the Challenge Directory

From the repository root: Check the directory: The expected structure is:

```bash
cd challenges/fence
```

**Expected:** fence/
├── README.md
└── solver/
    ├── solve.py
    ├── ntru_attack.py
    └── ntru_bkz.py

### analysis: 19.1 Enter the Challenge Directory (command 2)

From the repository root: Check the directory: The expected structure is:

```bash
ls -la
```

**Expected:** fence/
├── README.md
└── solver/
    ├── solve.py
    ├── ntru_attack.py
    └── ntru_bkz.py

### analysis: 19.2 Create a Virtual Environment

Activate it: Verify Python:

```bash
python3 -m venv .venv
```

### analysis: 19.2 Create a Virtual Environment (command 2)

Activate it: Verify Python:

```bash
source .venv/bin/activate
```

### analysis: 19.2 Create a Virtual Environment (command 3)

Activate it: Verify Python:

```bash
python3 --version
```

### analysis: 19.3 Install Dependencies

Upgrade pip: Install fpylll: Verify the installation: Expected:

```bash
python3 -m pip install --upgrade pip
```

**Expected:** fpylll OK

### analysis: 19.3 Install Dependencies (command 2)

Upgrade pip: Install fpylll: Verify the installation: Expected:

```bash
python3 -m pip install fpylll
```

**Expected:** fpylll OK

### analysis: 19.3 Install Dependencies (command 3)

Upgrade pip: Install fpylll: Verify the installation: Expected:

```bash
python3 -c "from fpylll import IntegerMatrix, LLL, BKZ; print('fpylll OK')"
```

**Expected:** fpylll OK

### analysis: Polynomial Arithmetic

These reproduce the challenge's custom polynomial operations.

**Expected:** tr()
sb()
ml()
dv()
iv()
pm()
sh()

### analysis: Cryptographic Layer

These reproduce:

**Expected:** ky()
dc()
...
SHA3-256 key derivation
HMAC-SHA256 verification
SHAKE-256 keystream generation

## Source

- Repository: `amirali-cheraghi-cyber/olympics-ctf-2026-writeups`
- Path: `challenges/fence/README.md`
- Commit: `891f27238701e2a460b4b94721129c6266120924`
- URL: https://github.com/amirali-cheraghi-cyber/olympics-ctf-2026-writeups/blob/891f27238701e2a460b4b94721129c6266120924/challenges/fence/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
