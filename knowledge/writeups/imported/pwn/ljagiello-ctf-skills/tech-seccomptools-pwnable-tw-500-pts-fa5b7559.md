# SeccompTools — pwnable.tw (500 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-60C5714A5CE71AD0`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/seccomptools.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-pwn/pwnable-tw/seccomptools.md
> License: see source
> Validation: unverified
> Verification: imported
> Category: pwn

**Category:** `pwn`
**Subcategory:** `seccomp`
**Platform:** ctf-skills
**Difficulty:** 

## Description

---
tags:
 - arbitrary-write
 - seccomp-bypass
 - timing-side-channel
platform: pwnable.tw
points: 500
arch: x86-64
libc: glibc-2.23
relro: full
canary: yes
nx: yes
pie: yes
references:
 - https://pwnable.tw/challenge/
description: "A heap write primitive in seccomp rule management permits overwriting __free_hook to trigger a BPF filter oracle disclosing memory contents."
proof-of-concept: no
---

# SeccompTools — pwnable.tw (500 pts)

← Back to pwnable.tw Challenge Index

> `nc chall.pwnable.tw 10408`
>
> Flag: `<REDACTED_FLAG>`

## Challenge Overview

A seccomp BPF rule editor/emulator (x86-64, PIE, Full RELRO, NX, Stack Canary) built against glibc 2.23. The program lets users create custom BPF (Berkeley Packet Filter) seccomp rules, disassemble them, emulate them, and install them into the kernel. It loads example rules from files via `fopen`/`fread` and validates that rules "allow ORW" before installing them. After loading an example, the `FILE *stream` pointer is

## Concept

---
tags:
 - arbitrary-write
 - seccomp-bypass
 - timing-side-channel
platform: pwnable.tw
points: 500
arch: x86-64
libc: glibc-2.23
relro: full
canary: yes
nx: yes
pie: yes
references:
 - https://pwnable.tw/challenge/
description: "A heap write primitive in seccomp rule management permits overwriting __free_hook to trigger a BPF filter oracle disclosing memory contents."
proof-of-concept: no
---

# SeccompTools — pwnable.tw (500 pts)

← Back to pwnable.tw Challenge Index

> `nc chall.pwnable.tw 10408`
>
> Flag: `<REDACTED_FLAG>`

## Challenge Overview

A seccomp BPF rule editor/emulator (x86-64, PIE, Full RELRO, NX, Stack Canary) built against glibc 2.23. The program lets users create custom BPF (Berkeley Packet Filter) seccomp rules, disassemble them, emulate them, and install them into the kernel. It loads example rules from files via `fopen`/`fread` and validates th

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Converted from public write-up; not executed. https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-pwn/pwnable-tw/seccomptools.md

## Indicators

- SeccompTools — pwnable.tw (500 pts)
- hardware
- A seccomp BPF rule editor/emulator (x86-64, PIE, Full RELRO, NX, Stack Canary) built against glibc 2.23. The program lets users create custom BPF (Berkeley Packet Filter) seccomp r
- Challenge Overview

## Tools

Python, checksec, file

## Phases

### recon: Challenge Overview

A seccomp BPF rule editor/emulator (x86-64, PIE, Full RELRO, NX, Stack Canary) built against glibc 2.23. The program lets users create custom BPF (Berkeley Packet Filter) seccomp rules, disassemble them, emulate them, and install them into the kernel. It loads example rules from files via `fopen`/`fread` and validates that rules "allow ORW" before installing them. After loading an example, the `FILE *stream` pointer is stored in BSS and later `fclose`'d.

```python
checksec:
  Arch:     amd64-64-little
  RELRO:    Full RELRO           # GOT not writable
  Stack:    Canary found
  NX:       NX enabled
  PIE:      PIE enabled
```

**Expected:** Produce the intermediate result or answer.

### exploitation: V1 — BPF_LEN Emulator/Kernel Differential (Primary, Exploitable)

**Root Cause:** The program's BPF emulator does **not** implement the `BPF_LD | BPF_LEN` instruction (opcode `0x80`). In the emulator, `A` remains 0 after this instruction. In the real Linux kernel seccomp, `BPF_LEN` loads `sizeof(struct seccomp_data)` = **64** into `A`.

This creates a **parser differential**: a rule can be crafted that passes the emulator's ORW validation check but installs a completely different policy in the kernel.

**Impact:** Allows installing arbitrary seccomp filters that the ORW validation doesn't see.

```python
Emulator:  BPF_LEN → A = 0  (unimplemented, A unchanged)
Kernel:    BPF_LEN → A = 64 (sizeof(struct seccomp_data))

# Bypass the ORW check:
BPF_STMT(BPF_LD | BPF_LEN, 0)          # emulator: A=0, kernel: A=64
BPF_JUMP(BPF_JEQ, 64, bypass_to_real, 0)  # emulator: false→allow, kernel: true→real_filter
BPF_STMT(BPF_RET, SECCOMP_RET_ALLOW)    # emulator always reaches here
# ... actual malicious filter follows (kernel only) ...
```

**Expected:** Produce the intermediate result or answer.

### exploitation: V2 — SECCOMP_RET_ERRNO Makes `open()` Return 0 (Exploitable)

**Root Cause:** When a seccomp filter returns `SECCOMP_RET_ERRNO(0)` for the `open` syscall, the kernel skips the syscall and returns 0 (no error). Since fd 0 = stdin, `fopen()` receives a `FILE *` backed by fd 0 (stdin). Subsequent `fread()` from this stream reads user input instead of a file.

**Impact:** The user controls `filter_size` (up to 0xffff) via the first 2 bytes sent, while `filter_buf` is at a fixed BSS offset (`0x203080`). Sending size `0x1008` overflows past the 0x1000-byte `filter_buf` and overwrites the adjacent `stream` pointer at `filter_buf + 0x1000`.

```python
// In the binary, loading an example rule:
stream = fopen("allow_orw.bpf", "rb");   // open() → blocked by seccomp → returns 0 (stdin)
fread(filter_buf, 1, filter_size, stream); // reads from stdin!
// filter_size comes from the first 2 bytes of the "file" (user-controlled)
```

**Expected:** Produce the intermediate result or answer.

### exploitation: V3 — BSS `stream` Pointer Overwrite → FSOP (Exploitable)

**Root Cause:** The `FILE *stream` pointer lives 0x1000 bytes after `filter_buf` in BSS. By overflowing via V2, the attacker replaces `stream` with a pointer to a forged `_IO_FILE_plus` structure in the same buffer. When the program calls `fclose(stream)`, it follows the fake vtable to attacker-controlled code.

**Impact:** Full control of RIP when `fclose` dispatches through the fake vtable.

```python
// After fread overflow:
// filter_buf[0x1000] now contains &fake_FILE (points back into filter_buf)
fclose(stream);  // → calls fake_vtable->__finish(fake_FILE)
```

**Expected:** Produce the intermediate result or answer.

### exploitation: V4 — Seccomp Side-Channel Oracle for Address Leak (Exploitable)

**Root Cause:** BPF filters can inspect `seccomp_data` fields including `instruction_pointer` (libc code address of the syscall instruction) and syscall arguments (`args[0]`–`args[5]`, which include buffer addresses). By returning `SECCOMP_RET_ERRNO` when a specific bit is set and `SECCOMP_RET_ALLOW` otherwise, the attacker creates a side-channel oracle.

The oracle works by observing whether `fread` (which calls `read` internally) succeeds or blocks:
- If the filter returns `ERRNO` for a `read`, `fread` retries in a loop → the program appears to hang (no output).
- If the filter returns `ALLOW`, the `read` succeeds → the program prints "Done!".

**Impact:** Leaks PIE base (from `args[0]` = buffer address in `read`) and libc base (from `instruction_pointer` = address of `read` syscall) bit-by-bit or byte-by-byte.

```python
struct seccomp_data {
    int   nr;                  // offset 0x00: syscall number
    __u32 arch;                // offset 0x04
    __u64 instruction_pointer; // offset 0x08: libc address!
    __u64 args[6];             // offset 0x10: includes buffer addresses (PIE leak)
};
```

**Expected:** Produce the intermediate result or answer.

### exploitation: Exploit Flow (Universal Across All Solutions)

All 16 solutions follow the same three-phase structure:

**Expected:** Produce the intermediate result or answer.

### exploitation: Phase 1 — Leak Addresses via Seccomp Oracle

Install a BPF filter (bypassing the ORW check via V1) that uses the side-channel oracle (V4) to leak:
- **PIE base**: from `seccomp_data.args[0]` (the buffer address passed to `read`) or `seccomp_data.args[1]`
- **libc base**: from `seccomp_data.instruction_pointer` (the libc address where `read` syscall is executed)

**Expected:** Produce the intermediate result or answer.

### exploitation: Phase 2 — Overflow BSS via Forced stdin Read

Install a new filter that makes `open()` return `ERRNO(0)` (V2) for the specific example file. Trigger the "load example" code path → `fopen` returns a `FILE *` backed by stdin → `fread` reads attacker-controlled data → overflow `filter_buf` (0x1000 bytes) + overwrite `stream` pointer (V3).

**Expected:** Produce the intermediate result or answer.

### exploitation: Phase 3 — FSOP via Fake FILE Structure

The overflowed buffer contains a forged `_IO_FILE_plus` structure with a fake vtable. When `fclose(stream)` is called, it dispatches through the fake vtable, giving RIP control.

**Expected:** Produce the intermediate result or answer.

### exploitation: Path A — `system("/bin/sh")` or `system(";sh;")` via vtable hijack (~50%)

**Used by:** Solutions 370, 821, 14, 2972, 3972, 38838, 408

Place `"/bin/sh"` or `";sh;"` in the `_flags` field of the fake FILE. Point the vtable's `__finish` or `__close` entry at `system`. When `fclose` calls `vtable->__finish(fp)`, it executes `system(fp)` where `fp` starts with the shell command string.

Some solutions use `_IO_str_overflow` or `_vtable_offset` tricks to call `system` through `_IO_str_jumps` instead of directly forging the entire vtable.

**Expected:** Produce the intermediate result or answer.

### analysis: Recognize Challenge Overview

A seccomp BPF rule editor/emulator (x86-64, PIE, Full RELRO, NX, Stack Canary) built against glibc 2.23. The program lets users create custom BPF (Berkeley Packet Filter) seccomp rules, disassemble them, emulate them, and install them into the kernel. It loads example rules from files via fopen/fread and validates that rules "allow ORW" before installing them. After loading an example, the FILE *stream pointer is stored in BSS and later fclose'd.

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```bash
checksec:
  Arch:     amd64-64-little
  RELRO:    Full RELRO           # GOT not writable
  Stack:    Canary found
  NX:       NX enabled
  PIE:      PIE enabled
```

## Lessons Learned

- Identify the challenge class before choosing a tool.
- Document the exact command/script that produced the answer.

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/seccomptools.md`
- Commit: ``
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-pwn/pwnable-tw/seccomptools.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/seccomptools.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/seccomptools.md#challenge-overview

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
