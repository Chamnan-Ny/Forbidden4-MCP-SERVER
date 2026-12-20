# 13-lantern (meta finale)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-13AD49750FA6AF00`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: crypto/13-lantern.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/13-lantern.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

lantern.sealed (11.6 MB — the proof), notebooks.txt (seven spines, each with one 64-bit number written under it, in the author's hand), shelf-slips.txt, verify, and taunt.wav.

## Concept

lantern.sealed (11.6 MB — the proof), notebooks.txt (seven spines, each with one 64-bit number written under it, in the author's hand), shelf-slips.txt, verify, and taunt.wav.

## Objective

Reproduce the documented solution for 13-lantern (meta finale) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What it's keyed by

## Tools

file

## Phases

### analysis: What it's keyed by

This is the payoff of the entire chain. The finale is not keyed by the seven flags from stages 06 through 12 — a team holding all seven flags still cannot open it. It's keyed by seven non-flag internal secrets, one per prior stage, each one a specific canonical byte string produced only by fully solving that stage's own artifact: Each share is derived as: Five of the seven secrets are ambiguous as naively recovered, and each requires a stage-specific convention to pin down the one canonical form

Documented artifact:
share_i = first 8 bytes of SHA-256(canonical bytes of secret i)

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `crypto/13-lantern.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/crypto/13-lantern.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
