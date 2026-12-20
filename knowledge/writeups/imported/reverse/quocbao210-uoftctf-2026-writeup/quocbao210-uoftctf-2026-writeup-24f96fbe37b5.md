# Symbol of Hope — Write Up (215 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-879D57B60B75133A`
> Repository: quocbao210/UofTCTF-2026-WriteUp
> Original path: UofTCTF/Reverse/Symbol of Hope/WRITEUP.md
> Source: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Reverse/Symbol%20of%20Hope/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** UofTCTF
**Difficulty:** 

## Description

This challenge hides the flag in two layers: 1. UPX packing: the provided binary is compressed/packed, so static tools (strings/disassembly) show very little useful code. 2. Obfuscated checker logic: after unpacking, the program doesn’t compare your input to the flag directly. Instead it: takes your 42‑character input, runs it through 4200 tiny transformations (functions f_0 … f_4199), then compares the transformed bytes to a hardcoded 42‑byte array called expected. The “challenge” is to reverse those transformations to recover the original input that would produce expected — i.e., the flag. The clue in the description (“symbol of hope”) points toward symbolic / automated reasoning instead of manually reversing thousands of operations.

## Concept

This challenge hides the flag in two layers: 1. UPX packing: the provided binary is compressed/packed, so static tools (strings/disassembly) show very little useful code. 2. Obfuscated checker logic: after unpacking, the program doesn’t compare your input to the flag directly. Instead it: takes your 42‑character input, runs it through 4200 tiny transformations (functions f_0 … f_4199), then compares the transformed bytes to a hardcoded 42‑byte array called expected. The “challenge” is to reverse those transformations to recover the original input that would produce expected — i.e., the flag. The clue in the description (“symbol of hope”) points toward symbolic / automated reasoning instead of manually reversing thousands of operations.

## Objective

Reproduce the documented solution for Symbol of Hope — Write Up (215 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2) Quick recon (first commands you should run)
- Option B: If you don’t have UPX installed
- 4) Understand what the program does (high level)
- 5) Find the final check and the target bytes

## Tools

python, objdump, strings, file

## Phases

### recon: 2) Quick recon (first commands you should run)

You should notice: It’s an ELF 64-bit Linux executable. strings includes UPX! → very strong hint it’s UPX packed. UPX is a common packer in CTFs: it compresses the program and adds a small “unpacker stub” that restores the original code at runtime.

```bash
file checker
strings -n 4 checker | head
```

### analysis: Option B: If you don’t have UPX installed

Download a UPX release from GitHub, extract it, and run its upx binary. (That’s what was done in this solve.) After unpacking, confirm: In this challenge, checker.unpacked becomes not stripped, meaning it keeps symbols like main, expected, and f_0… which makes reversing much easier.

```bash
file checker.unpacked
```

### analysis: 4) Understand what the program does (high level)

Disassemble main: What you’ll see (in plain English): 1. Read a line from stdin (fgets). 2. Remove newline using strcspn. 3. Require the input length to be exactly 42. 4. Copy those 42 bytes into a local buffer. 5. Call f_0(buffer) which starts a long chain. So your input must be exactly 42 characters (not counting the newline).

```bash
objdump -d -Mintel --disassemble=main checker.unpacked
```

### analysis: 5) Find the final check and the target bytes

Look at the last function in the chain: f_4200 does: memcmp(buf, expected, 0x2a) (0x2a = 42) prints Yes if equal, otherwise No. The bytes named expected live in .rodata: So the program is basically: “Transform your 42 bytes → compare against a fixed 42‑byte array.”

```bash
objdump -d -Mintel --disassemble=f_4200 checker.unpacked
```

### analysis: 5) Find the final check and the target bytes (command 2)

Look at the last function in the chain: f_4200 does: memcmp(buf, expected, 0x2a) (0x2a = 42) prints Yes if equal, otherwise No. The bytes named expected live in .rodata: So the program is basically: “Transform your 42 bytes → compare against a fixed 42‑byte array.”

```bash
objdump -s -j .rodata checker.unpacked | head -n 80
```

### analysis: 6) What are `f_0` … `f_4199` doing?

Use nm to see there are thousands of functions: If you disassemble a few, you’ll notice a pattern: each f_i modifies one byte at some index like buf[0x13] or buf[0x22] the modification is a simple invertible operation, e.g.: XOR with a constant NOT (~x) NEG (-x) add/sub a constant rotate bits (ROL/ROR) swap high/low nibbles (like 0xAB -> 0xBA) multiply by a constant (mod 256) then it calls the next function (call f_{i+1}) This is “death by a thousand cuts”: nothing is hard individually, but manu

```bash
nm -n checker.unpacked | rg '^.* f_[0-9]+$' | head
```

### exploitation: 8) Automated solution (step-by-step)

This repo includes a solver script: solve.py What it does: 1. Opens checker.unpacked as an ELF and reads: .text (code) .rodata (contains expected) symbols (f_0…f_4200, rol8, ror8, expected) 2. Disassembles each function f_i with Capstone. 3. For each f_i: extracts which byte index is being modified (0..41) emulates the small instruction sequence for all 256 input byte values records the mapping in_byte -> out_byte inverts it to get out_byte -> in_byte 4. Starts from expected and applies the inve

```bash
python3 solve.py
```

### analysis: 9) Validate the result

Take the printed flag and test it: If it prints Yes, you’re done.

```bash
printf 'FLAG_HERE\n' | ./checker
```

## Source

- Repository: `quocbao210/UofTCTF-2026-WriteUp`
- Path: `UofTCTF/Reverse/Symbol of Hope/WRITEUP.md`
- Commit: `2fa6a29f1e60a85bdb174d9b7f10e5648166675d`
- URL: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Reverse/Symbol%20of%20Hope/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
