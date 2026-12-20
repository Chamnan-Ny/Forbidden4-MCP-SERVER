# format string 2 picoCTF 2024 Solution - picoctf 2024 format string 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D88CAC32D4B830E`
> Repository: url/picoctfsolutions-com-472aaeae0f
> Original path: https://picoctfsolutions.com/picoctf-2024-format-string-2
> Source: https://picoctfsolutions.com/picoctf-2024-format-string-2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

This program is not impressed by cheap parlor tricks like reading arbitrary data off the stack. To impress this program you must change data on the stack!

## Concept

This program is not impressed by cheap parlor tricks like reading arbitrary data off the stack. To impress this program you must change data on the stack!

## Objective

Apply the documented picoctf 2024 format string 2 technique when a challenge shows the same pattern.

## Prerequisites

- pwntools Payload BuilderPack integers into little-endian bytes (p32 / p64), unpack bytes back to integers, and build flat ROP payloads with offset-based insertion.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- This program is not impressed by cheap parlor tricks like reading arbitrary data off the stack. To impress this program you must change data on the stack!
- picoctf 2024 format string 2

## Tools

wget, netcat, pwntools

## Phases

### analysis: Recognize picoctf 2024 format string 2

This program is not impressed by cheap parlor tricks like reading arbitrary data off the stack. To impress this program you must change data on the stack!

### exploitation: picoctf 2024 format string 2

Apply the documented picoctf 2024 format string 2 technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://artifacts.picoctf.net/c_rhea/15/vuln
 &&
\

wget
 https://artifacts.picoctf.net/c_rhea/15/vuln.c
 &&
\

pip
 install
 pwntools
 &&
\

nc
 rhea.picoctf.net
```

## Source

- Repository: `url/picoctfsolutions-com-472aaeae0f`
- Path: `https://picoctfsolutions.com/picoctf-2024-format-string-2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2024-format-string-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
