# Safe House

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-186BD2EB7EE8F3B8`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: safe-house-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/safe-house-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

SUBMIT reads from the connection into a 64-byte stack buffer. The read length is taken from the low byte of the requested size, so SUBMIT 255 accepts enough data to overwrite the saved return address. It is 0x48 bytes from the start of that buffer. The executable is non-PIE, so the internal helper routines have stable addresses. The solver uses a short ROP chain to call the service's own relay and frame-sending functions; it does not need a shell or a libc leak.

## Concept

SUBMIT reads from the connection into a 64-byte stack buffer. The read length is taken from the low byte of the requested size, so SUBMIT 255 accepts enough data to overwrite the saved return address. It is 0x48 bytes from the start of that buffer. The executable is non-PIE, so the internal helper routines have stable addresses. The solver uses a short ROP chain to call the service's own relay and frame-sending functions; it does not need a shell or a libc leak.

## Objective

Reproduce the documented solution for Safe House and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reproducing the result
- Reproducing the result (command 2)
- Result

## Tools

netcat, python, file

## Phases

### analysis: Reproducing the result

Service: nc chal.sunshinectf.games 26007 Python 3 is sufficient; the solver uses only the standard library: A different target can be supplied with --host and --port:

```bash
python solve.py
```

### analysis: Reproducing the result (command 2)

Service: nc chal.sunshinectf.games 26007 Python 3 is sufficient; the solver uses only the standard library: A different target can be supplied with --host and --port:

```bash
python solve.py --host chal.sunshinectf.games --port 26007
```

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `safe-house-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/safe-house-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
