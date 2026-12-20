# Total Recall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CAD478E6D04DFF1B`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: total-recall-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/total-recall-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The entry point calls 0x401016. That routine pushes the stack pointer and writes the pushed eight-byte value to standard output. The value is the stack address before the push; call it L. The routine then reads 0x18 bytes into [rsp-0x40] and returns. The entry point makes a second call, to 0x40104f: At this second call, rsp is L, so the input buffer is L-0x80. Its saved return address is at [L], exactly 0x80 bytes from the buffer start. The stack leak gives the address needed to place the return chain.

## Concept

The entry point calls 0x401016. That routine pushes the stack pointer and writes the pushed eight-byte value to standard output. The value is the stack address before the push; call it L. The routine then reads 0x18 bytes into [rsp-0x40] and returns. The entry point makes a second call, to 0x40104f: At this second call, rsp is L, so the input buffer is L-0x80. Its saved return address is at [L], exactly 0x80 bytes from the buffer start. The stack leak gives the address needed to place the return chain.

## Objective

Reproduce the documented solution for Total Recall and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reading the control flow
- Reproducing the result
- Reproducing the result (command 2)
- Result

## Tools

netcat, python, file

## Phases

### analysis: Reading the control flow

The entry point calls 0x401016. That routine pushes the stack pointer and writes the pushed eight-byte value to standard output. The value is the stack address before the push; call it L. The routine then reads 0x18 bytes into [rsp-0x40] and returns. The entry point makes a second call, to 0x40104f: At this second call, rsp is L, so the input buffer is L-0x80. Its saved return address is at [L], exactly 0x80 bytes from the buffer start. The stack leak gives the address needed to place the return

**Expected:** lea rsi, [rsp-0x80]
mov rdi, 0
mov rdx, 0x400
mov rax, 0
syscall
ret

### analysis: Reproducing the result

Service: nc chal.sunshinectf.games 26003 The solver uses only the Python standard library. Python 3.8 or newer is sufficient: The default target is chal.sunshinectf.games:26003. A different target or file path can be supplied:

```bash
python solve.py
```

### analysis: Reproducing the result (command 2)

Service: nc chal.sunshinectf.games 26003 The solver uses only the Python standard library. Python 3.8 or newer is sufficient: The default target is chal.sunshinectf.games:26003. A different target or file path can be supplied:

```bash
python solve.py --host chal.sunshinectf.games --port 26003 --path ./flag.txt
```

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `total-recall-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/total-recall-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
