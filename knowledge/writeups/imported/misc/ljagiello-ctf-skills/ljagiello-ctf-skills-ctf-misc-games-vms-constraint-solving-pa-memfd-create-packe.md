# CTF Misc - Games, VMs & Constraint Solving (Part 3) - memfd create Packed Binaries

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-233931376823DE8A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#memfd-create-packed-binaries
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Key insight: Binaries using memfd_create execute payloads entirely in memory, leaving no file on disk. Intercept the decrypted payload before fexecve by hooking memfd_create or dumping /proc/pid/fd/ entries, then analyze the dumped binary normally.

## Concept

Apply the documented memfd create Packed Binaries technique when a challenge shows the same pattern.

## Objective

Apply the documented memfd create Packed Binaries technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Key insight: Binaries using memfd_create execute payloads entirely in memory, leaving no file on disk. Intercept the decrypted payload before fexecve by hooking memfd_create or dum
- memfd create Packed Binaries

## Tools

python, file, pycryptodome

## Phases

### analysis: Recognize memfd create Packed Binaries

Key insight: Binaries using memfd_create execute payloads entirely in memory, leaving no file on disk. Intercept the decrypted payload before fexecve by hooking memfd_create or dumping /proc/pid/fd/ entries, then analyze the dumped binary normally.

### exploitation: memfd create Packed Binaries

Apply the documented memfd create packed binaries technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Cipher import ARC4
cipher = ARC4.new(b"key")
decrypted = cipher.decrypt(encrypted_data)
open("dumped", "wb").write(decrypted)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#memfd-create-packed-binaries

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
