# SafeGreet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4F0005802F8E88EF`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: pwn/safegreet/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/pwn/safegreet/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

This greeting service was hardened by the security team. They enabled a stack canary to prevent buffer overflows. But there's something odd about how the server handles connections... nc 4445 Attachment: safegreet (stripped binary)

## Concept

The fork symbol tells us the server forks for each connection. Forking (not execing) means every child inherits the parent's stack canary.

## Objective

Reproduce the documented solution for SafeGreet and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Strings analysis
- Find vuln()
- Find vuln() (command 2)
- Step 3 — Canary Brute-Force Theory

## Tools

netcat, python, pwntools, checksec, objdump, strings, file, ghidra

## Phases

### analysis: Strings analysis

The fork symbol tells us the server forks for each connection. Forking (not execing) means every child inherits the parent's stack canary.

```bash
strings safegreet
fork          ← fork-based server (key observation!)
flag.txt
Canary cracked! Flag:    ← win function exists
Name:
```

### analysis: Find vuln()

The function called after the banner has: Stack layout: Offset to canary: 72 bytes Offset to saved RIP: 88 bytes (after correct canary)

Documented artifact:
sub $0x50, %rsp           ; allocates 80 bytes
mov %fs:0x28, %rax        ; load canary from thread-local storage
mov %rax, -0x8(%rbp)      ; store canary at RBP-0x08
...
lea -0x50(%rbp), %rax     ; buf address = RBP-0x50
mov $0x80, %edx           ; read 128 bytes  ← overflow!
call read@plt
...
mov -0x8(%rbp), %rax      ; check canary
sub %fs:0x28, %rax
je   .normal_return
call __stack_chk_fail      ; canary mismatch → abort

### analysis: Find vuln() (command 2)

The function called after the banner has: Stack layout: Offset to canary: 72 bytes Offset to saved RIP: 88 bytes (after correct canary)

Documented artifact:
RBP-0x50 → buf[64]      (64 bytes)
         → padding[8]   (8 bytes of alignment)
RBP-0x08 → canary[8]    ← 72 bytes from start of buf
RBP+0x00 → saved RBP    (8 bytes)
RBP+0x08 → saved RIP    (8 bytes)  ← target

### exploitation: Step 3 — Canary Brute-Force Theory

On x86-64, the stack canary is: 8 bytes long Byte 0 (LSB) is always 0x00 (prevents strcpy-based leaks) Bytes 1–7 are random per process (set once at startup, inherited on fork) Since the server forks (not execs) for each connection, the canary is the same in every child. We can recover it byte-by-byte: Worst case: 1 + 7 × 256 = 1793 reconnections. Distinguishing correct vs wrong: Correct byte: function completes normally → "Goodbye!\n" in response Wrong byte: stack_chk_fail kills the child → con

Documented artifact:
For i in 0..7:
  canary[i] = 0x00  (for i=0)
  or:
  For b in 0x00..0xFF:
    Send: b'A'*72 + known_canary[:i] + bytes([b])
    If "Goodbye!" received → b is correct; break
    If connection drops → wrong byte (stack check failed)

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `pwn/safegreet/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/pwn/safegreet/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
