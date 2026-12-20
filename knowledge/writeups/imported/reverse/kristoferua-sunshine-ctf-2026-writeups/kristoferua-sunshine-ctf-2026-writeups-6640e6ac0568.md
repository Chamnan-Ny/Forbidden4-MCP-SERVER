# FlameOn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB55ED050E5DC701`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: flame-on-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/flame-on-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The BPS header describes a 512 KiB input and a 1 MiB output. Among its patch actions is a 71-byte literal block placed at target offset 0x8000B. The routine begins by reading bytes from $8022,X, stops at a zero byte, XORs each preceding byte with 0x5A, and writes the result to $7EC100,X. The encoded string starts 23 bytes into that block, at target offset 0x80022: The final 00 is the terminator. XORing the preceding bytes with 0x5A gives the flag.

## Concept

The BPS header describes a 512 KiB input and a 1 MiB output. Among its patch actions is a 71-byte literal block placed at target offset 0x8000B. The routine begins by reading bytes from $8022,X, stops at a zero byte, XORs each preceding byte with 0x5A, and writes the result to $7EC100,X. The encoded string starts 23 bytes into that block, at target offset 0x80022: The final 00 is the terminator. XORing the preceding bytes with 0x5A gives the flag.

## Objective

Reproduce the documented solution for FlameOn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The encoded routine
- Reproducing the result
- Result

## Tools

python

## Phases

### analysis: The encoded routine

The BPS header describes a 512 KiB input and a 1 MiB output. Among its patch actions is a 71-byte literal block placed at target offset 0x8000B. The routine begins by reading bytes from $8022,X, stops at a zero byte, XORs each preceding byte with 0x5A, and writes the result to $7EC100,X. The encoded string starts 23 bytes into that block, at target offset 0x80022: The final 00 is the terminator. XORing the preceding bytes with 0x5A gives the flag.

**Expected:** 29 2F 34 21 1C 6B 3B 17 69 05 35 14 05 17 6E 28 6B 6A 27 00

### analysis: Reproducing the result

The included script reads the BPS action stream, locates the literal routine, and decodes its zero-terminated string: Expected output:

```bash
python solve.py challenge/ctf.bps
```

**Expected:** Literal block at target offset 0x8000b
Ciphertext: 29 2f 34 21 1c 6b 3b 17 69 05 35 14 05 17 6e 28 6b 6a 27
Flag: <REDACTED_FLAG>

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `flame-on-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/flame-on-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
