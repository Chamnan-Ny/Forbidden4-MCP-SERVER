# Phantom JTAG — Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-148688EB514BD0F2`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: Hardware/Phantom_JTAG/solve/solve.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Phantom_JTAG/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Simulated JTAG debug port with IEEE 1149.1 TAP state machine. The debug interface is locked and requires a key to unlock. Once unlocked, memory can be read to extract the flag.

## Concept

JTAG TAP state machine: IEEE 1149.1 defines a 16-state FSM controlled by TMS signal IR/DR registers: Instruction Register selects the operation, Data Register carries parameters/results Debug port locking: Many chips have a lock mechanism requiring a key to enable debug access Memory dump via JTAG: Once debug is unlocked, arbitrary memory reads are possible

## Objective

Reproduce the documented solution for Phantom JTAG — Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steps

## Tools

netcat

## Phases

### analysis: Steps

1. Connect: 2. Reset the TAP controller: 3. Read device IDCODE: Returns 0x4BA00477 (ARM Cortex-M like device). 4. Unlock debug interface — load IR instruction 0x5 and send key 0xDEAD: Check with state — should show "Debug: UNLOCKED". 5. Read memory — load MEM_READ instruction (IR 0x8): 6. Dump flag from memory at 0x1000: The first dr sends the address, the second reads the 32-bit word at that address. Repeat for addresses 0x1000, 0x1004, 0x1008... until the full flag is recovered. 7. Convert the

```bash
nc  3400
```

**Expected:** reset
...
ir 1
dr 00000000 32
...
ir 5
dr DEAD 16
...
ir 8
...
dr 1000 16
dr 00000000 32

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `Hardware/Phantom_JTAG/solve/solve.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Phantom_JTAG/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
