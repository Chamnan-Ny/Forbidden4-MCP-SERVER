# Phantom JTAG

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-56F30B18F8A241FD`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: Hardware/Phantom_JTAG/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Phantom_JTAG/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

A JTAG debug port on a WIRED-MED module is partially accessible. The debug interface is locked, but the TAP controller still responds to state transitions. Navigate the IEEE 1149.1 state machine, read the device IDCODE, unlock the debug interface, and extract secrets from memory. JTAG Port: tcp/:3400 Format: ESPILON{...}

## Concept

JTAG TAP state machine: IEEE 1149.1 defines a 16-state FSM controlled by the TMS signal. TDI/TDO carry shift register data; TCK clocks transitions. IR/DR registers: The Instruction Register selects the active operation; the Data Register carries parameters and results for that operation. Debug port locking: Many chips implement a proprietary lock mechanism requiring a secret key to enable debug memory access. Memory dump via JTAG: Once debug is unlocked, arbitrary memory reads become possible — a common firmware extraction technique used in hardware security research.

## Objective

Reproduce the documented solution for Phantom JTAG and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2 — Reset the TAP controller
- Step 3 — Read device IDCODE
- Step 4 — Unlock the debug interface
- Step 6 — Dump flag from memory

## Tools

netcat, python, git

## Phases

### analysis: Step 2 — Reset the TAP controller

The TAP state machine enters Test-Logic-Reset, then shifts to Run-Test/Idle.

**Expected:** reset

### analysis: Step 3 — Read device IDCODE

Load IR instruction 0x1 (IDCODE), then shift out the 32-bit DR: Returns 0x4BA00477 — an ARM Cortex-M style IDCODE.

**Expected:** ir 1
dr 00000000 32

### analysis: Step 4 — Unlock the debug interface

Load the proprietary lock control instruction (IR=0x5) and send the 16-bit unlock key 0xDEAD: Verify: Output should now show: Debug: UNLOCKED

**Expected:** ir 5
dr DEAD 16
...
state

### flag_recovery: Step 6 — Dump flag from memory

Send address 0x1000 as the first DR, then read back the 32-bit word: The second dr reads the 32-bit little-endian word at address 0x1000. Repeat for addresses 0x1004, 0x1008, etc. until the flag is complete. Convert each little-endian 32-bit word to 4 ASCII bytes and concatenate.

**Expected:** dr 1000 16
dr 00000000 32

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `Hardware/Phantom_JTAG/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Phantom_JTAG/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
