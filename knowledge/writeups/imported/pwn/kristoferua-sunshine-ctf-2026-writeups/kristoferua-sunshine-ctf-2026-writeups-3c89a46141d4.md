# RoboCall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-88F4015BA60D2C90`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: RoboCall-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/RoboCall-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Unknown
**Difficulty:** 

## Description

At startup, main calls place_flag(). It copies the flag into thirteen four-byte chunks at known stack depths listed in CHUNK_DEPTH. The cancellation path asks several questions and then prints a local integer. When the final confirmation is left empty, that integer is never assigned a new value. By choosing how deeply the IVR menus are nested before reaching cancellation, the integer lands on top of one of the flag chunks. The service prints the four bytes as a decimal integer. The menu path for the first chunk is: 1. Enter 42 at the top menu to disable the artificial delay. 2. Choose Call (1), then Report an outage (2), and enter any address. This returns to a nested start menu at depth 0x4

## Concept

At startup, main calls place_flag(). It copies the flag into thirteen four-byte chunks at known stack depths listed in CHUNK_DEPTH. The cancellation path asks several questions and then prints a local integer. When the final confirmation is left empty, that integer is never assigned a new value. By choosing how deeply the IVR menus are nested before reaching cancellation, the integer lands on top of one of the flag chunks. The service prints the four bytes as a decimal integer. The menu path for the first chunk is: 1. Enter 42 at the top menu to disable the artificial delay. 2. Choose Call (1), then Report an outage (2), and enter any address. This returns to a nested start menu at depth 0x4

## Objective

Reproduce the documented solution for RoboCall and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reproducing the result
- Result

## Tools

netcat, python

## Phases

### analysis: Reproducing the result

Connect to the challenge service: Follow the cancellation path at each depth listed above. The included decoder converts the observed decimal values into four-byte little-endian chunks:

```bash
python decode_leaks.py
```

**Expected:** nc sunshinectf.games 26199

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `RoboCall-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/RoboCall-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
