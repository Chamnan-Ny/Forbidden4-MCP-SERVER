# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1DD09BF0ADC0DAAD`
> Repository: quocbao210/UofTCTF-2026-WriteUp
> Original path: UofTCTF/Pwn/Baby bof/WRITEUP.md
> Source: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Pwn/Baby%20bof/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** UofTCTF
**Difficulty:** 

## Description

Public uoftctf write-up for Imported HTML.

## Concept

Public uoftctf write-up for Imported HTML.

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, pwntools, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
In this challenge you’ll find a `win()` function and a `main()` that uses `gets()` + `strlen()`.

### `win()`

`win()` calls `system("/bin/sh")`. This is your goal: redirect execution to `win()` (a “ret2win”).

### `main()`

The important part of `main()` looks like:

- stack allocates **0x10 bytes** → a **16-byte** buffer on the stack
- `gets(buf)` reads your input into that buffer (unsafe)
- `strlen(buf)` checks if it’s `> 0xE` (14)
- if longer: prints “Thats suspicious.” and exits
- else: prints `Hi, %s!` and returns normally

This is the “fake safety” check you bypass with a NUL byte.

## Exploitation strategy

### Step 1: Bypass the “safe” length check

Send a NUL byte as the very first byte of your input:

- `buf[0] = 0x00`
- `strlen(buf)` returns `0`
- check passes even though you’ll keep sending more bytes

You usually can’t type a NUL into `nc` by hand, so use a script (recommended) or a `printf` pipeline.

### Step 2: Find the overflow offset (where RIP is)

On x86_64 with a typical stack frame:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** So the offset from the start of `buf` to the saved return address (RIP) is:

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
That means after 24 bytes, the next 8 bytes you send become the return address.

### Step 3: Jump to `win()` (ret2win)

Because NX is enabled, we don’t run shellcode; we just return into existing code:

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** In practice, it’s common to add a single `ret` gadget before `win()` to fix 16-byte stack alignment issues when calling `system()`:

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
You can use any `ret` instruction in the binary; one easy one is the `ret` at the end of `_init` (often near the start of the file).

## Final payload layout (what we send)

This is the working payload for this binary:

- `\\x00` + `A` * 23 → total 24 bytes (fills `buf` + saved RBP)
- `ret` gadget address (8 bytes, little endian)
- `win` address (8 bytes, little endian)

So:

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
For this challenge build:

- `win = 0x4011f6`
- an easy `ret = 0x40101a`

## Step-by-step solve script (no pwntools required)

Create a file `solve.py` somewhere (or just run this as a one-off) and run it with Python 3:

## Source

- Repository: `quocbao210/UofTCTF-2026-WriteUp`
- Path: `UofTCTF/Pwn/Baby bof/WRITEUP.md`
- Commit: `2fa6a29f1e60a85bdb174d9b7f10e5648166675d`
- URL: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Pwn/Baby%20bof/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
