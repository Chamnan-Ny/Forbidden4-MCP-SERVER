# The Broken Time Capsule

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5412CC48249714A6`
> Repository: WolvSec/WolvCTF-2026-Challenges-Public
> Original path: Rev/Time Capsule/solution/SOLUTION.md
> Source: https://github.com/WolvSec/WolvCTF-2026-Challenges-Public/blob/e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54/Rev/Time%20Capsule/solution/SOLUTION.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** WolvCTF 2026 Challenges Public
**Difficulty:** 

## Description

The file begins with a ten-byte header: The validator program follows. Each instruction is seven bytes: opcode, register a, register b, and a 32-bit little-endian immediate. After it are two-byte decoder operations, then the payload. The validator has eight 32-bit registers. Useful instructions include: Relative jumps are measured in instructions from the instruction after the jump. Arithmetic wraps at 32 bits. The program maintains two rolling states, in r0 and r4, and mixes each input slot into both. Parity branches select different mixing constants. The two CHECK instructions compare both states with their targets to pin the input. After the checks pass, the program folds the input slots

## Concept

The file begins with a ten-byte header: The validator program follows. Each instruction is seven bytes: opcode, register a, register b, and a 32-bit little-endian immediate. After it are two-byte decoder operations, then the payload. The validator has eight 32-bit registers. Useful instructions include: Relative jumps are measured in instructions from the instruction after the jump. Arithmetic wraps at 32 bits. The program maintains two rolling states, in r0 and r4, and mixes each input slot into both. Parity branches select different mixing constants. The two CHECK instructions compare both states with their targets to pin the input. After the checks pass, the program folds the input slots

## Objective

Reproduce the documented solution for The Broken Time Capsule and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Backup structure
- Recover the input
- Decode the payload

## Tools

file

## Phases

### analysis: Backup structure

The file begins with a ten-byte header: The validator program follows. Each instruction is seven bytes: opcode, register a, register b, and a 32-bit little-endian immediate. After it are two-byte decoder operations, then the payload. The validator has eight 32-bit registers. Useful instructions include: Relative jumps are measured in instructions from the instruction after the jump. Arithmetic wraps at 32 bits. The program maintains two rolling states, in r0 and r4, and mixes each input slot int

**Expected:** TCAP | version | validator instruction count | decoder op count | marker | payload length (little-endian)

### exploitation: Recover the input

Each candidate slot is one byte, giving a 2^32 search space. The rolling transformations are reversible when a candidate slot is known: add, XOR, rotate, multiplication by an odd constant, and x ^= x >> n all have inverses over 32 bits. This makes a meet-in-the-middle search practical: 1. Emulate the validator forward for every pair (slot-1, slot-2) and store the two intermediate states. 2. Starting from the two target states, run the validator stages backward for every pair (slot-3, slot-4), fo

**Expected:** 53 167 18 233

### exploitation: Decode the payload

The second program is a per-byte instruction stream. Its operations XOR a slot, add or subtract an immediate, rotate a byte, combine it with one byte of the rolling state, or XOR an index-derived value. After each payload byte, the VM updates its 32-bit state using both the plaintext and the original byte. Keep that feedback update in the same order when emulating. Run the challenge with the recovered sequence: The organizer-side emulator is in solution/solve.py; it runs both VM stages once the

```bash
./time_capsule 53 167 18 233 backup.tc
```

## Source

- Repository: `WolvSec/WolvCTF-2026-Challenges-Public`
- Path: `Rev/Time Capsule/solution/SOLUTION.md`
- Commit: `e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54`
- URL: https://github.com/WolvSec/WolvCTF-2026-Challenges-Public/blob/e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54/Rev/Time%20Capsule/solution/SOLUTION.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
