# CTF Reverse - Dynamic Analysis Tools - GDB Commands at strcmp to Recover Dynamic XOR Key (TAMUctf 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EA504624944BE522`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/tools-dynamic.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-dynamic.md#gdb-register-side-channel-on-putchar-picoctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The binary decrypts a flag one character at a time and calls putchar() with a usleep() between prints. Rather than wait out the sleeps, set a breakpoint on putchar@plt and log $rdi (on glibc x86-64 the character lives there) at every hit. A GDB logging loop dumps the full flag in milliseconds regardless of the artificial delay.

## Concept

The binary decrypts a flag one character at a time and calls putchar() with a usleep() between prints. Rather than wait out the sleeps, set a breakpoint on putchar@plt and log $rdi (on glibc x86-64 the character lives there) at every hit. A GDB logging loop dumps the full flag in milliseconds regardless of the artificial delay.

## Objective

Apply the documented GDB Commands at strcmp to Recover Dynamic XOR Key (TAMUctf 2019) technique when a challenge shows the same pattern.

## Prerequisites

- Install: pip install frida-tools frida; pip install angr

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The binary decrypts a flag one character at a time and calls putchar() with a usleep() between prints. Rather than wait out the sleeps, set a breakpoint on putchar@plt and log $rdi
- GDB Register Side-Channel on putchar() (picoCTF 2018)
- Custom-VM binaries look opaque until you can see the program counter, next opcode, stack, and heap simultaneously. radare2's panel mode (V!) lets you pin all four views on one scre
- radare2 Visual Panels for Custom VM Tracing (OTW Advent 2018)
- You need the exact register state at shellcode entry but gdb is unavailable or hooked. Preload libSegFault.so (shipped with glibc) and crash the program: it prints a full register
- libSegFault.so Register Dump at Crash (OTW Advent 2018)
- 12 MB binary with 300k+ basic blocks performs chained hash checks on argv[1]. Walk every block via r2pipe, classify each instruction as hash/cmp/jmp/print, build a constraint graph
- r2pipe Binary Walking + DP Constraint Solver (OTW Advent 2018)
- (Obfuscaxor): Binary uses the obfy C++ template obfuscator to bury a simple enc(input) XOR loop under thousands of opaque predicates. The terminal check is still strcmp(expected_ci
- GDB Commands at strcmp to Recover Dynamic XOR Key (TAMUctf 2019)

## Tools

gdb, file, radare2, strace, python

## Phases

### analysis: Recognize GDB Commands at strcmp to Recover Dynamic XOR Key (TAMUctf 2019)

(Obfuscaxor): Binary uses the obfy C++ template obfuscator to bury a simple enc(input) XOR loop under thousands of opaque predicates. The terminal check is still strcmp(expected_ciphertext, enc(input)) — so instead of unwinding obfy, break at the strcmp call and dump both operands:

### exploitation: GDB Commands at strcmp to Recover Dynamic XOR Key (TAMUctf 2019)

Apply the documented gdb commands at strcmp to recover dynamic xor key (tamuctf 2019) technique with challenge-specific parameters and inspect the result.

```bash
disassemble verify_key
# ... 0x5555555560b9 : call   strcmp@plt
break *verify_key+96
commands
  silent
  printf "RDI (expected): "
  x/4xg $rdi
  printf "RSI (computed): "
  x/4xg $rsi
  continue
end
run
```

### analysis: GDB Commands at strcmp to Recover Dynamic XOR Key (TAMUctf 2019) (implementation 2)

Apply the documented gdb commands at strcmp to recover dynamic xor key (tamuctf 2019) technique with challenge-specific parameters and inspect the result.

```python
# input_char ^ key = computed_char, and we want: target_char ^ key = target_input
def to_ans(got_A, expected):
    return chr(got_A ^ ord('A') ^ expected)

# Sanity: flip just one byte of input and confirm only one computed byte moves.
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/tools-dynamic.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-dynamic.md#gdb-register-side-channel-on-putchar-picoctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-dynamic.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-dynamic.md#radare2-visual-panels-for-custom-vm-tracing-otw-advent-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-dynamic.md#libsegfaultso-register-dump-at-crash-otw-advent-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-dynamic.md#r2pipe-binary-walking-dp-constraint-solver-otw-advent-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-dynamic.md#gdb-commands-at-strcmp-to-recover-dynamic-xor-key-tamuctf-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
