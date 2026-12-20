# Motor City Hotwire — Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-428C0D32B382E22E`
> Repository: WolvSec/WolvCTF-2026-Challenges-Public
> Original path: Rev/Motor City Hotwire/solution/WRITEUP.md
> Source: https://github.com/WolvSec/WolvCTF-2026-Challenges-Public/blob/e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54/Rev/Motor%20City%20Hotwire/solution/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** WolvCTF 2026 Challenges Public
**Difficulty:** 

## Description

file / readelf -h: despite the .bin name it's a stripped ELF32 ARM, EABI5, Thumb (entry 0x8001, odd ⇒ Thumb/Cortex-M). Sections: .text @0x8000, .rodata @0x87cc, .bss @0x9920. Disassemble with objdump -d -M force-thumb (or Ghidra/Cortex-M).

## Concept

file / readelf -h: despite the .bin name it's a stripped ELF32 ARM, EABI5, Thumb (entry 0x8001, odd ⇒ Thumb/Cortex-M). Sections: .text @0x8000, .rodata @0x87cc, .bss @0x9920. Disassemble with objdump -d -M force-thumb (or Ghidra/Cortex-M).

## Objective

Reproduce the documented solution for Motor City Hotwire — Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 6. Recover the key and flag
- Automated solver

## Tools

python, objdump, strings, file, ghidra

## Phases

### flag_recovery: 6. Recover the key and flag

Dump the PRNG-generated tables from the emulator (or reimplement the init), rebuild F/mix, invert from the seed: key = mix⁻¹(seed) = 0x1B869BC58E96B90B (send 27 02 1B869BC58E96B90B) Feed it back to the ECU (or decrypt the .rodata ciphertext offline with SHA256(0 ‖ key ‖ ctr)):

Documented artifact:
67 02
<REDACTED_FLAG>

### exploitation: Automated solver

solve.py firmware.bin — reconstructs the init, inverts the network, recovers the key, locates the ciphertext in the binary, and prints the flag. stdlib only: firmware via emulation.

Documented artifact:
recovered key : 0x1B869BC58E96B90B   (send: 27 02 1B869BC58E96B90B)
flag          : <REDACTED_FLAG>

## Source

- Repository: `WolvSec/WolvCTF-2026-Challenges-Public`
- Path: `Rev/Motor City Hotwire/solution/WRITEUP.md`
- Commit: `e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54`
- URL: https://github.com/WolvSec/WolvCTF-2026-Challenges-Public/blob/e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54/Rev/Motor%20City%20Hotwire/solution/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
