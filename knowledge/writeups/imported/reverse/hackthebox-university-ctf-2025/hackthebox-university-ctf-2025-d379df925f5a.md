# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EE99A5339F4B1EF5`
> Repository: hackthebox/university-ctf-2025
> Original path: reversing/Starshard Reassembly/README.md
> Source: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/reversing/Starshard%20Reassembly/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** University CTF 2025
**Difficulty:** 

## Description

Starshard Reassembly 16th 12 2025 Prepared By: kailash Challenge Author: kailash Difficulty: Easy Classification: Official

## Concept

Starshard Reassembly 16th 12 2025 Prepared By: kailash Challenge Author: kailash Difficulty: Easy Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic reversing knowledge
- Use of a decompiler

## Tools

strings, file, ghidra, radare2

## Phases

### analysis: Analyzing the code

When we unzip the challenge archive, we are not provided with any source code - only a single file: memory_minder - a Mach-O 64‑bit executable compiled for macOS (x86_64). This already tells us something important: If we try to run it on Linux, we immediately get: exec format error which means that anyone using Linux must rely on a tool such as lipo, otool, or a macOS VM/emulator to execute or debug the binary. Because the challenge gives us only a Mach‑O binary and no actual Go source code, we

Documented artifact:
⛄ Twillie Snowdrop's Memory-Minder
The snowglobe clouds... Enter the scrambled memory to restore the truth.
>

**Expected:** gives us only a Mach‑O binary and no actual Go source code, we must treat this as a black‑box RE challenge and analyze the binary using tools like Ghidra.

### analysis: Inspecting `main.main` in Ghidra

Before diving into the per-byte methods, it is important to understand how the program is wired together. The main.main function is extremely large and noisy due to Go’s runtime, but it contains the actual control flow of the challenge. Below is a shortened excerpt of the decompiler output: /* Many unreachable blocks removed by Ghidra */ void main.main(void) { internal/abi.ITab *piVar1; int cap; uint8 *extraout_RDX; undefined len; int iVar2; internal/abi.Type *et; ... while (local_338 <= *(undef

Documented artifact:
### What this tells us

- The `shards` list is constructed **directly inside** `**main.main**` by assigning 28 itab pointers (`R0` through `R27`).
- Go stores interface values as `(itab pointer, data pointer)`, so the `itab` is what we must inspect to find methods.
- `Match()` determines the scrambled input.
- `Expected()` contains one returned flag byte.
- The decompiler output is misleading because Go injects stack guards, panic wrappers, and internal ABI logic. **The real logic exists in the assembly, not in the decompiled C-like view.**

### How ITables connect everything

Each of the following entries:

**Expected:** result:
...
## Getting the flag

To solve the challenge, we must extract the contents of each `Expected()` function and read the byte used. We can then combine them into a byte array to get the flag.

### analysis: Inspecting `main.main` in Ghidra (command 2)

Before diving into the per-byte methods, it is important to understand how the program is wired together. The main.main function is extremely large and noisy due to Go’s runtime, but it contains the actual control flow of the challenge. Below is a shortened excerpt of the decompiler output: /* Many unreachable blocks removed by Ghidra */ void main.main(void) { internal/abi.ITab *piVar1; int cap; uint8 *extraout_RDX; undefined len; int iVar2; internal/abi.Type *et; ... while (local_338 <= *(undef

Documented artifact:
represents **one interface object** implementing the two required methods:

- `Match(b byte) bool`
- `Expected() byte`

By examining each itab in Ghidra, we find pointers to their method wrappers. We then follow those pointers into the executable section to retrieve the real logic.

This is why the `main.main` function is crucial: it tells us the **exact order** of R0→R27, which is the order of the flag bytes.

### Understanding the objective

Since we have no source code, our job is to reconstruct what the binary does. Through analysis (Ghidra → function discovery → navigating Go runtime structures), we identify:

- The binary expects a **scrambled string** of fixed length.
- Each character is checked via a `Match()` method implemented by different Go types.
- If all characters match, the program dynamically assembles the **flag bytes** using `Expected()` values.
- These bytes are returned **one per function**, meaning the flag never exists contiguously in `.rod

**Expected:** result:
...
## Getting the flag

To solve the challenge, we must extract the contents of each `Expected()` function and read the byte used. We can then combine them into a byte array to get the flag.

### analysis: Inspecting `main.main` in Ghidra (command 3)

Before diving into the per-byte methods, it is important to understand how the program is wired together. The main.main function is extremely large and noisy due to Go’s runtime, but it contains the actual control flow of the challenge. Below is a shortened excerpt of the decompiler output: /* Many unreachable blocks removed by Ghidra */ void main.main(void) { internal/abi.ITab *piVar1; int cap; uint8 *extraout_RDX; undefined len; int iVar2; internal/abi.Type *et; ... while (local_338 <= *(undef

Documented artifact:
This is just metadata , we must **follow cross‑references** into the real code.

## The misleading decompiler view

When opening `main.(*R0).Expected`, Ghidra shows something like:

**Expected:** result:
...
## Getting the flag

To solve the challenge, we must extract the contents of each `Expected()` function and read the byte used. We can then combine them into a byte array to get the flag.

## Source

- Repository: `hackthebox/university-ctf-2025`
- Path: `reversing/Starshard Reassembly/README.md`
- Commit: `9b92e41b064dcb366cb530282f6cd6bcb5e95522`
- URL: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/reversing/Starshard%20Reassembly/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
