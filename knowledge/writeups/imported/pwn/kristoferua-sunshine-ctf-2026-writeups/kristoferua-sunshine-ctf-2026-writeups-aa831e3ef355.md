# Homemaker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C236F90D888E55C5`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: homemaker-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/homemaker-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Unknown
**Difficulty:** 

## Description

Each card has this layout: The CRC starts at zero and uses polynomial 0x2f, most-significant bit first. The first card must have body 01 13 37 c3 5f: opcode 1 followed by the service key 0x1337c35f. Opcode 2 writes data to a 256-byte local area. The routine calculates n = body_length - 1 and accepts n <= capacity, but its copy loop runs from zero through n, inclusive. It therefore copies one byte more than the size it checked.

## Concept

Each card has this layout: The CRC starts at zero and uses polynomial 0x2f, most-significant bit first. The first card must have body 01 13 37 c3 5f: opcode 1 followed by the service key 0x1337c35f. Opcode 2 writes data to a 256-byte local area. The routine calculates n = body_length - 1 and accepts n <= capacity, but its copy loop runs from zero through n, inclusive. It therefore copies one byte more than the size it checked.

## Objective

Reproduce the documented solution for Homemaker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Card framing
- Reproducing the result
- Reproducing the result (command 2)
- Result

## Tools

python, file

## Phases

### analysis: Card framing

Each card has this layout: The CRC starts at zero and uses polynomial 0x2f, most-significant bit first. The first card must have body 01 13 37 c3 5f: opcode 1 followed by the service key 0x1337c35f. Opcode 2 writes data to a 256-byte local area. The routine calculates n = body_length - 1 and accepts n <= capacity, but its copy loop runs from zero through n, inclusive. It therefore copies one byte more than the size it checked.

**Expected:** ESC [ | body length (big-endian, 2 bytes) | body | CRC-8 | ESC \

### analysis: Reproducing the result

The solver uses Python 3.8 or newer and only the standard library: The default target is sunshinectf.games:26008. It can be overridden: Expected output:

```bash
python solve.py
```

**Expected:** <REDACTED_FLAG>

### analysis: Reproducing the result (command 2)

The solver uses Python 3.8 or newer and only the standard library: The default target is sunshinectf.games:26008. It can be overridden: Expected output:

```bash
python solve.py --host sunshinectf.games --port 26008
```

**Expected:** <REDACTED_FLAG>

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `homemaker-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/homemaker-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
