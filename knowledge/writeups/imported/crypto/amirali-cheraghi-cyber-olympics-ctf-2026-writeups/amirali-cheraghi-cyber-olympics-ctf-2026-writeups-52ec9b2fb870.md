# Less is more — OLYMPICS CTF 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7136C7AD0D5A24E`
> Repository: amirali-cheraghi-cyber/olympics-ctf-2026-writeups
> Original path: challenges/Less is more/README.md
> Source: https://github.com/amirali-cheraghi-cyber/olympics-ctf-2026-writeups/blob/891f27238701e2a460b4b94721129c6266120924/challenges/Less%20is%20more/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

Challenge name: Less is more Download: https://ctf.olympics.tech/tasks/new_less_is_more_ea1eac39bcc48aec35b0e24fedd620acacca68a9.txz The challenge implements a custom signing/commitment device using: finite-field linear algebra over F_827 Cauchy matrices secret column permutations secret scaling vectors Merkle trees challenge/response transcripts an iterative state mechanism SHAKE256 XOR-based vault encryption The final flag is encrypted inside flag.enc. The intended cryptographic construction is reasonably complicated, but the implementation contains an information leak in the iteration/skip mechanism.

## Concept

The vulnerable code is: Instead of preserving the current challenge state, the implementation replaces one position with the previous transcript's state. The intended behavior should effectively have been independent of the previous self.state. Instead: This creates a cross-transcript dependency. That dependency is the central bug.

## Objective

Reproduce the documented solution for Less is more — OLYMPICS CTF 2026 and recover the flag.

## Prerequisites

- Install: sudo apt install -y python3 python3-pip xz-utils; pip3 install --user numpy

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Files

## Tools

curl, python, file

## Phases

### analysis: Files

Recommended directory structure: The original solver was not preserved, so no runnable solve_less.py is included.

**Expected:** less-is-more/
├── README.md
├── challenge.py
└── flag.enc

## Lessons Learned

- large finite-field matrices
- secret permutations
- secret scaling vectors
- Merkle commitments
- SHAKE256
- XOR-based encryption
- Cryptographic security can fail through protocol state and metadata leakage even when the underlying primitives themselves are secure.

## Source

- Repository: `amirali-cheraghi-cyber/olympics-ctf-2026-writeups`
- Path: `challenges/Less is more/README.md`
- Commit: `891f27238701e2a460b4b94721129c6266120924`
- URL: https://github.com/amirali-cheraghi-cyber/olympics-ctf-2026-writeups/blob/891f27238701e2a460b4b94721129c6266120924/challenges/Less%20is%20more/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
