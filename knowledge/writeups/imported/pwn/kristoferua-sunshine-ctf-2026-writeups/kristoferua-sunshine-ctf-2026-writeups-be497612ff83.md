# Print Print Revolution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-74AAE0E7090877E1`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: print-print-revolution-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/print-print-revolution-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The renderer accepts positional conversions such as %7$s and %7$w. The seventh argument is a pointer; %7$s prints the string at that address, while %7$w stores the eighth argument as a qword at the seventh argument's address. The input buffer itself supplies the positional arguments. I put the format expression at the start of the line, terminate it with a NUL, and place packed qwords at the corresponding argument offsets. This gives a read primitive for an address and a write primitive for an address/value pair. The solver uses these to read memory without relying on a local copy of libc.

## Concept

The renderer accepts positional conversions such as %7$s and %7$w. The seventh argument is a pointer; %7$s prints the string at that address, while %7$w stores the eighth argument as a qword at the seventh argument's address. The input buffer itself supplies the positional arguments. I put the format expression at the start of the line, terminate it with a NUL, and place packed qwords at the corresponding argument offsets. This gives a read primitive for an address and a write primitive for an address/value pair. The solver uses these to read memory without relying on a local copy of libc.

## Objective

Reproduce the documented solution for Print Print Revolution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reproducing the result
- Reproducing the result (command 2)
- Result

## Tools

python

## Phases

### analysis: Reproducing the result

Python 3.8 or later is sufficient; the solver uses only the standard library: The default target is chal.sunshinectf.games:26002. Override it with --host and --port:

```bash
python solve.py
```

### analysis: Reproducing the result (command 2)

Python 3.8 or later is sufficient; the solver uses only the standard library: The default target is chal.sunshinectf.games:26002. Override it with --host and --port:

```bash
python solve.py --host chal.sunshinectf.games --port 26002
```

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `print-print-revolution-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/print-print-revolution-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
