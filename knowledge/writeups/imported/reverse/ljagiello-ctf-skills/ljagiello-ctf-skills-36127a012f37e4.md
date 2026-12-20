# Unicorn CPU Emulation - Custom VM Emulation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D557D825C2BE0F64`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/unicorn-emulation.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/unicorn-emulation.md#setup-scaffold
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

emu_start(begin, until, timeout, count) — timeout is microseconds, count is insn limit. Reaching until, emu_stop() in a hook, or an unmapped fetch ends emulation. Map stack away from 0x0 so null derefs fault instead of silently succeeding.

## Concept

emu_start(begin, until, timeout, count) — timeout is microseconds, count is insn limit. Reaching until, emu_stop() in a hook, or an unmapped fetch ends emulation. Map stack away from 0x0 so null derefs fault instead of silently succeeding.

## Objective

Apply the documented Keystone + Unicorn Trace Inversion technique when a challenge shows the same pattern.

## Prerequisites

- emu_start(begin, until, timeout, count) — timeout is microseconds, count is insn limit. Reaching until, emu_stop() in a hook, or an unmapped fetch ends emulation. Map stack away from 0x0 so null derefs fault instead of silently succeeding. Install: pip install unicorn==2.1.2 capstone keystone-engine

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- emu_start(begin, until, timeout, count) — timeout is microseconds, count is insn limit. Reaching until, emu_stop() in a hook, or an unmapped fetch ends emulation. Map stack away fr
- Setup Scaffold
- Packers use retf/retfq to switch modes. Unicorn cannot switch mid-run — stop, create a new Uc in the target mode, copy state, resume. retf pops EIP(4)+CS(2)=6B; retfq pops RIP(8)+C
- Mixed-Mode 64 to 32 via retf
- Firmware touches fixed peripheral addresses (UART 0x40000000, GPIO, timers) that are unmapped. Map the page and hook MEM_READ/MEM_WRITE, or use mmio_map.
- Firmware MMIO Emulation
- Unicorn as a GDB backend lets you inspect without ptrace artifacts, using GEF/pwndbg.
- GDB Stub Integration
- Binary applies add/sub/xor/rol/ror transforms with no memory effects (MeePwn 2017). Invert by reversing the trace and swapping inverse ops, re-assemble with Keystone, emulate with
- Keystone + Unicorn Trace Inversion
- s-runtime.md for the GDB call rax + ptrace bypass variant.
- Shellcode Unpack
- above. For LLVM IR lifting, see tools-advanced.md.
- Custom VM Emulation

## Tools

python, gdb

## Phases

### analysis: Recognize Custom VM Emulation

above. For LLVM IR lifting, see tools-advanced.md.

### exploitation: Custom VM Emulation

Apply the documented custom vm emulation technique with challenge-specific parameters and inspect the result.

```python
from unicorn import *
from unicorn.x86_const import *

mu = Uc(UC_ARCH_X86, UC_MODE_64)
mu.mem_map(0x400000, 0x10000); mu.mem_write(0x400000, vm_stub)
mu.mem_map(0x500000, 0x10000); mu.mem_write(0x500000, BYTECODE)
mu.mem_map(0x7fff0000, 0x10000)
mu.reg_write(UC_X86_REG_RSP, 0x7fff0000 + 0xff00)
mu.reg_write(UC_X86_REG_RSI, 0x500000)

def hook_dispatch(mu, address, size, user_data):
    pc = mu.reg_read(UC_X86_REG_RSI)
    print(f"op=0x{mu.mem_read(pc, 1)[0]:02x} pc=<REDACTED_FLAG> RAX=<REDACTED_FLAG>")

mu.hook_add(UC_HOOK_CODE, hook_dispatch)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/unicorn-emulation.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/unicorn-emulation.md#setup-scaffold
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/unicorn-emulation.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/unicorn-emulation.md#mixed-mode-64-to-32-via-retf
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/unicorn-emulation.md#firmware-mmio-emulation
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/unicorn-emulation.md#gdb-stub-integration
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/unicorn-emulation.md#keystone-unicorn-trace-inversion
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/unicorn-emulation.md#shellcode-unpack
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/unicorn-emulation.md#custom-vm-emulation

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
