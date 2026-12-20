# Mad Libs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AE1B05D3E1914830`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: mad-libs-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/mad-libs-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** Unknown
**Difficulty:** 

## Description

The program reads each line with fgets and then calls printf(answer). The line fits in its stack buffer, so the issue is how the string is interpreted: tokens such as %p and %s make printf read additional arguments that the caller did not provide. The executable is PIE and has partial RELRO. The latter leaves the printf entry in the Global Offset Table writable. The supplied libc.so(1).6 provides the symbol offsets used below.

## Concept

The program reads each line with fgets and then calls printf(answer). The line fits in its stack buffer, so the issue is how the string is interpreted: tokens such as %p and %s make printf read additional arguments that the caller did not provide. The executable is PIE and has partial RELRO. The latter leaves the printf entry in the Global Offset Table writable. The supplied libc.so(1).6 provides the symbol offsets used below.

## Objective

Reproduce the documented solution for Mad Libs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Leaking the addresses
- Reproducing the result
- Reproducing the result (command 2)
- Result

## Tools

python

## Phases

### analysis: Leaking the addresses

The 47th positional value points to code at offset 0x11c9 in the executable. Sending %47$p gives the PIE base: The printf GOT slot is at pie_base + 0x4010. The first qword of the input appears as positional argument 8, so an address placed at byte offset 0x80 is argument 24. Putting the GOT address there and using %24$s prints the pointer stored in the slot. For the supplied library, printf is at offset 0x600f0 and system is at offset 0x58740:

**Expected:** pie_base = leaked_code_address - 0x11c9
...
libc_base = leaked_printf_address - 0x600f0
system    = libc_base + 0x58740

### analysis: Reproducing the result

The script uses only the Python standard library and connects to the challenge service: The host and port can be overridden: Expected output:

```bash
python solve.py
```

**Expected:** <REDACTED_FLAG>

### analysis: Reproducing the result (command 2)

The script uses only the Python standard library and connects to the challenge service: The host and port can be overridden: Expected output:

```bash
python solve.py --host chal.sunshinectf.games --port 26001
```

**Expected:** <REDACTED_FLAG>

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `mad-libs-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/mad-libs-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
