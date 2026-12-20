# De-ASLR — pwnable.tw (500 pts) - Available Gadgets

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-79C52AB80371AF1A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/de_aslr.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/de_aslr.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A minimal x86-64 binary with gets() as the sole imported function — no output functions, no syscall gadget, no write/puts/printf. Full RELRO prevents GOT overwrites. The core challenge: defeat ASLR without any leak channel in the binary itself.

## Concept

A minimal x86-64 binary with gets() as the sole imported function — no output functions, no syscall gadget, no write/puts/printf. Full RELRO prevents GOT overwrites. The core challenge: defeat ASLR without any leak channel in the binary itself.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A minimal x86-64 binary with gets() as the sole imported function — no output functions, no syscall gadget, no write/puts/printf. Full RELRO prevents GOT overwrites. The core chall
- Challenge Overview
- The decompiled program is trivial:
- Binary Analysis
- From libc_csu_init and other code (No PIE, so all addresses are fixed):
- Available Gadgets

## Tools

checksec

## Phases

### analysis: Recognize Available Gadgets

From libc_csu_init and other code (No PIE, so all addresses are fixed):

### exploitation: Available Gadgets

Apply the documented available gadgets technique with challenge-specific parameters and inspect the result.

```asm
0x4005c3: pop rdi ; ret
0x4005c1: pop rsi ; pop r15 ; ret
0x4005bd: pop rsp ; pop r13 ; pop r14 ; pop r15 ; ret    # stack pivot
0x4005ba: pop rbx ; pop rbp ; pop r12 ; pop r13 ; pop r14 ; pop r15 ; ret
0x4005a0: mov rdx, r13 ; mov rsi, r14 ; mov edi, r15d ; call [r12+rbx*8]  # ret2csu CALL
0x4005a9: call [r12+rbx*8]                                # ret2csu CALL (alt entry)
0x400562: push r14 ; ... (csu_init prologue, stores r14 to stack/memory)
0x4004f8: adc dword [rbp+0x48], edx ; mov ebp, esp ; call deregister  # arithmetic write
0x4004a0: pop rbp ; ret
0x400554: leave ; ret                                      # stack pivot via RBP
0x400440: _start                                           # re-enters main, grows stack
0x400536: main
0x4003f9: ret                                              # ret sled
0x400495: jmp rax
0x4005ce: add byte ptr [rax], al ; ret                     # byte-level memory write
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/de_aslr.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/de_aslr.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/de_aslr.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/de_aslr.md#binary-analysis
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/de_aslr.md#available-gadgets

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
