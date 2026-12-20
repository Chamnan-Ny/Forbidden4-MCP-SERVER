# writeups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2002230D8565C15B`
> Repository: umair-aziz025/CTF_WRITEUPS
> Original path: Ramadan CTF 2026/writeups/ruby_writeup.md
> Source: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/Ramadan%20CTF%202026/writeups/ruby_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Ramadan CTF 2026
**Difficulty:** 

## Description

﻿# Ruby CTF: VulnByDefault CTF Challenge: Ruby Category: Misc / Reverse Engineering Difficulty: Medium Flag: <REDACTED_FLAG>

## Concept

﻿# Ruby CTF: VulnByDefault CTF Challenge: Ruby Category: Misc / Reverse Engineering Difficulty: Medium Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for writeups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Challenge Overview
- 2.1 Provided Artifacts
- 3. Identifying the Architecture
- Stage 1: Initialize Data

## Tools

python, file, radare2

## Phases

### analysis: 1. Challenge Overview

The challenge prompt was essentially: Play the game and get the flag. At first glance, the challenge name Ruby suggested a programming-language challenge or maybe a scripting puzzle. That turned out to be a misdirection. The provided files were inside: That immediately changed the direction of the solve. A .schem file plus a full Minecraft world save strongly suggested that the real target was not source code, but a Minecraft-based logic or redstone system.

**Expected:** 1. ctf/new/dist/dist/
â”œâ”€â”€ challenge.schem
â””â”€â”€ MyWorld/

### analysis: 2.1 Provided Artifacts

The two important artifacts were: challenge.schem MyWorld/ Inside MyWorld, the key file was level.dat, which identified the world as: That was the first major clue.

**Expected:** LevelName: Computer v2 by mattbatwings

### analysis: 3. Identifying the Architecture

The level.dat string Computer v2 by mattbatwings pointed directly to Mattbatwings' public redstone CPU project. Using that clue, the architecture was identified as: From the public project materials, the following details were recovered: 16-bit instructions 1024 instruction memory slots Separate data memory An assembler with mnemonics like: nop, hlt, add, sub, nor, and, xor, rsh ldi, adi, jmp, brh, cal, ret, lod, str I/O ports mapped in the 240-255 range The number display is controlled through

**Expected:** BatPU-2

### analysis: Stage 1: Initialize Data

The program loads eight constants and stores them in data memory. Recovered values: The relevant instruction pattern looked like this in behavior:

**Expected:** 55, 101, 41, 100, 125, 57, 35, 109
...
RAM[0] = 55
RAM[1] = 101
RAM[2] = 41
RAM[3] = 100
RAM[4] = 125
RAM[5] = 57
RAM[6] = 35
RAM[7] = 109

### analysis: Stage 2: Process Pairs and Display Output

The second part of the program loops over those values in pairs: For each pair, it: 1. loads the first value 2. loads the second value 3. XORs them 4. writes the result to the number-display port

**Expected:** (RAM[0], RAM[1])
(RAM[2], RAM[3])
(RAM[4], RAM[5])
(RAM[6], RAM[7])

### analysis: 6. Important Reversal Detail

The key thing that made the solve click was interpreting the BatPU-2 STR instruction correctly. In this ISA: means: So when the disassembly showed instructions equivalent to: that does not mean "store into address 55" or "write to register 55". It means: Once that operand order was interpreted correctly, the program became straightforward.

**Expected:** STR base src offset
...
memory[base + offset] = src
...
LDI r1 0
LDI r2 55
STR r1 r2 0
...
RAM[0] = 55

### analysis: Pair 1

Perform the documented Pair 1 step.

**Expected:** 55 ^ 101 = 82

### analysis: Pair 2

Perform the documented Pair 2 step.

**Expected:** 41 ^ 100 = 77

### analysis: Pair 3

Perform the documented Pair 3 step.

**Expected:** 125 ^ 57 = 68

### analysis: Pair 4

So the four displayed outputs are: Concatenating them gives:

**Expected:** 35 ^ 109 = 78
...
82 77 68 78
...
82776878

### flag_recovery: 8. Final Flag

Perform the documented 8. Final Flag step.

**Expected:** <REDACTED_FLAG>

### analysis: 11. Reproduction Snippet

Once the values are known, the flag derivation is just:

```python
vals = [55, 101, 41, 100, 125, 57, 35, 109]
outs = [vals[i] ^ vals[i + 1] for i in range(0, 8, 2)]
print(outs)                       # [82, 77, 68, 78]
print(''.join(map(str, outs)))    # 82776878
```

## Source

- Repository: `umair-aziz025/CTF_WRITEUPS`
- Path: `Ramadan CTF 2026/writeups/ruby_writeup.md`
- Commit: `6146a7dc24011d0b95b3d937eafbe2cd343c24d8`
- URL: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/Ramadan%20CTF%202026/writeups/ruby_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
