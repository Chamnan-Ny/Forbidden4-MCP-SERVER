# CTF Misc - Games, VMs & Constraint Solving (Part 3) - Emulator ROM-Switching State Preservation (BSidesSF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF67B9EFEDBD829E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#emulator-rom-switching-state-preservation-bsidessf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(wromwarp): In emulator debuggers, the /load command may replace only the ROM program while preserving CPU state (registers, RAM, program counter). By switching between ROMs at specific PC values, you can execute arbitrary instruction sequences using instructions from different programs.

## Concept

Apply the documented Emulator ROM-Switching State Preservation (BSidesSF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Emulator ROM-Switching State Preservation (BSidesSF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (wromwarp): In emulator debuggers, the /load command may replace only the ROM program while preserving CPU state (registers, RAM, program counter). By switching between ROMs at spe
- Emulator ROM-Switching State Preservation (BSidesSF 2026)

## Tools

python, pwntools

## Phases

### analysis: Recognize Emulator ROM-Switching State Preservation (BSidesSF 2026)

(wromwarp): In emulator debuggers, the /load command may replace only the ROM program while preserving CPU state (registers, RAM, program counter). By switching between ROMs at specific PC values, you can execute arbitrary instruction sequences using instructions from different programs.

### exploitation: Emulator ROM-Switching State Preservation (BSidesSF 2026)

Apply the documented emulator rom-switching state preservation (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

**Expected:** 1. Load ROM_A (contains INIT that loads secret into RAM)
2. Step through ROM_A until secret data is in RAM
3. Note the current PC value
4. /load ROM_B (PC, registers, RAM all preserved)
5. ROM_B has a "display memory" instruction at the current PC
6. Step → executes ROM_B's display instruction, showing ROM_A's secret data

### analysis: Emulator ROM-Switching State Preservation (BSidesSF 2026) (implementation 2)

Apply the documented emulator rom-switching state preservation (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

```python
from pwn import *

p = remote('target', port)

# Load first ROM that initializes secret data
p.sendlineafter('> ', '/load rom_init.bin')
# Step until secret is in memory (determined by analysis)
for _ in range(42):
    p.sendlineafter('> ', '/step')

# Switch to ROM that displays memory at current PC
p.sendlineafter('> ', '/load rom_display.bin')
p.sendlineafter('> ', '/step')

# Read the leaked secret
flag = p.recvline().strip()
print(f"Flag: {flag}")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#emulator-rom-switching-state-preservation-bsidessf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
