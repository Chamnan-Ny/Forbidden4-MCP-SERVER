# Constructor - Reverse Engineering CTF Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F1A44D15173DD03F`
> Repository: devfire123/idekctf2025-writeups
> Original path: rev constructor.md
> Source: https://github.com/devfire123/idekctf2025-writeups/blob/8addc6b1561727d8090cd935a65178200d5eaf04/rev%20constructor.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

The binary is: ELF 64-bit: Linux executable for x86-64 architecture Statically linked: All dependencies are included in the binary Stripped: No debug symbols or function names are preserved

## Concept

The binary is: ELF 64-bit: Linux executable for x86-64 architecture Statically linked: All dependencies are included in the binary Stripped: No debug symbols or function names are preserved

## Objective

Reproduce the documented solution for Constructor - Reverse Engineering CTF Writeup and recover the flag.

## Prerequisites

- file - File type identification strings - String extraction readelf - ELF file analysis objdump - Disassembly and section analysis gdb - Debugging (attempted) Python - Custom decryption script

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- File Information
- Basic Testing
- 1. String Analysis
- 2. Section Analysis

## Tools

python, gdb, objdump, strings, file

## Phases

### analysis: File Information

The binary is: ELF 64-bit: Linux executable for x86-64 architecture Statically linked: All dependencies are included in the binary Stripped: No debug symbols or function names are preserved

```bash
file chall
chall: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), statically linked, stripped
```

### analysis: Basic Testing

The program expects a command line argument and outputs "Wrong!" for incorrect input, suggesting it's checking for a specific flag.

```bash
./chall
👀

./chall test
Wrong!
```

**Expected:** outputs "Wrong!" for incorrect input, suggesting it's checking for a specific flag.

### analysis: 1. String Analysis

Found key strings that indicate the program validates input and outputs success/failure messages.

```bash
strings chall
...
Correct!
Wrong!
...
```

**Expected:** outputs success/failure messages.

### analysis: 2. Section Analysis

The presence of .init_array is crucial - this section contains function pointers to constructor functions that run before main().

```bash
readelf -S chall
Section Headers:
  [ 1] .init             PROGBITS         0000000000401000
  [ 2] .text             PROGBITS         0000000000401010
  [ 6] .init_array       INIT_ARRAY       0000000000404fb0
  [ 7] .fini_array       FINI_ARRAY       0000000000404fc8
  [ 4] .rodata           PROGBITS         0000000000403000
```

### recon: 3. Constructor Functions Discovery

The .init_array contains three function pointers: 0x401290 (90124000 in little-endian) 0x401030 (30104000 in little-endian) 0x401050 (50104000 in little-endian)

```bash
objdump -s chall | grep -A 5 -B 5 "404fb0"
Contents of section .init_array:
 404fb0 90124000 00000000 30104000 00000000  ..@.....0.@.....
 404fc0 50104000 00000000                    P.@.....
```

### analysis: 5. Encrypted Data Location

The encrypted data starts at address 0x403040:

```bash
objdump -s chall | grep -A 5 -B 5 "403040"
Contents of section .rodata:
 403040 3321006d 5fab86b4 d42d363a 4e908ce3  3!.m_....-6:N...
 403050 cc2e096c 49b88ff7 cc224e4d 5eb880cb  ...lI...."NM^...
 403060 d3da2029 7002b7d1 b7c4               .. )p.....
```

**Expected:** 33 21 00 6d 5f ab 86 b4 d4 2d 36 3a 4e 90 8c e3 
cc 2e 09 6c 49 b8 8f f7 cc 22 4e 4d 5e b8 80 cb 
d3 da 20 29 70 02 b7 d1 b7 c4

## Source

- Repository: `devfire123/idekctf2025-writeups`
- Path: `rev constructor.md`
- Commit: `8addc6b1561727d8090cd935a65178200d5eaf04`
- URL: https://github.com/devfire123/idekctf2025-writeups/blob/8addc6b1561727d8090cd935a65178200d5eaf04/rev%20constructor.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
