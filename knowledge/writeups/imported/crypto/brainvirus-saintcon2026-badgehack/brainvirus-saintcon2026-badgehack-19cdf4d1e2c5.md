# SAINTCON 2026 Badge — Complete CTF, Achievement & Hardware Reference

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AC12B78270C43890`
> Repository: BrainVirus/SAINTCON2026-BadgeHack
> Original path: SAINTCON2026_BADGE_GUIDE.md
> Source: https://github.com/BrainVirus/SAINTCON2026-BadgeHack/blob/49373526e00e386a447698b4debd95974f020578/SAINTCON2026_BADGE_GUIDE.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** SAINTCON 2026 BADGE GUIDE.md
**Difficulty:** 

## Description

MCU: Raspberry Pi Pico 2 (RP2350, ARM Cortex-M33 Thumb-2), USB ID 2e8a:0009 Serial Interface: /dev/ttyACM0 (/dev/serial/by-id/usb-Raspberry_Pi_Pico_*-if00) Firmware Backup: badge_backup.bin (1,534,644 bytes, mapped at 0x10000000 in XIP flash, dumped via picotool) Supported USB Serial CLI Commands (0x10010180): HELP — Displays command summary and sample unlock code (SC_DUST_FLUX). IDENT — Prints current badge handle (IDENT "BrainVirus"). HANDLE — Updates persistent badge handle (stored in SRAM at 0x200021a8 and I2C EEPROM at 0x0010). UNLOCK — Validates (case-insensitive) against 30 64-bit achievement hashes (0x1000e0d0). CLEAR — Clears the terminal screen and reprints the starfield ASCII banner. FLAG — Queries badge CTF flags 1, 2, or 3. Supported Hardware Dock / UART Commands (0x1000fe80): $UNLOCK — Unlocks an achievement over the physical dock UART. $STATION ..., $ID ..., $GAME ..., $VO

## Concept

MCU: Raspberry Pi Pico 2 (RP2350, ARM Cortex-M33 Thumb-2), USB ID 2e8a:0009 Serial Interface: /dev/ttyACM0 (/dev/serial/by-id/usb-Raspberry_Pi_Pico_*-if00) Firmware Backup: badge_backup.bin (1,534,644 bytes, mapped at 0x10000000 in XIP flash, dumped via picotool) Supported USB Serial CLI Commands (0x10010180): HELP — Displays command summary and sample unlock code (SC_DUST_FLUX). IDENT — Prints current badge handle (IDENT "BrainVirus"). HANDLE — Updates persistent badge handle (stored in SRAM at 0x200021a8 and I2C EEPROM at 0x0010). UNLOCK — Validates (case-insensitive) against 30 64-bit achievement hashes (0x1000e0d0). CLEAR — Clears the terminal screen and reprints the starfield ASCII banner. FLAG — Queries badge CTF flags 1, 2, or 3. Supported Hardware Dock / UART Commands (0x1000fe80): $UNLOCK — Unlocks an achievement over the physical dock UART. $STATION ..., $ID ..., $GAME ..., $VO

## Objective

Reproduce the documented solution for SAINTCON 2026 Badge — Complete CTF, Achievement & Hardware Reference and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- A. `badge_hash64` Implementation (`0x10010a9c`)

## Tools

python, strings, file

## Phases

### analysis: A. `badge_hash64` Implementation (`0x10010a9c`)

Used both for validating UNLOCK codes (0x1000e0d0) and computing the 8-byte integrity checksum of the 32-byte EEPROM state structure (0x200021a8). It uses the 64-bit seed 0x50726f66506c756d ("PlumProf" in little-endian ASCII):

```python
def badge_hash64(data: bytes, seed: int = 0x50726f66506c756d) -> int:
    MASK64 = 0xFFFFFFFFFFFFFFFF
    C_INIT = 0x85ebca77c2b2ae63
    M1     = 0x27d4eb2f165667c5
    A1     = 0x9e3779b97f4a7c15
    M2     = 0xc2b2ae3d27d4eb4f
    A2     = 0x165667b19e3779f9

    h = (seed ^ C_INIT) & MASK64
    length = len(data)
    idx = 0

    while idx + 8  0:
        tail = int.from_bytes(data[idx:], "little")
        h ^= tail
    h = (h * M1 + A1) & MASK64

    h ^= length
    h = (h * M2 + A2) & MASK64
    h ^= (h >> 33)
    h = (h * M1 + A1) & MASK64
    h ^= (h >> 29)
    h = (h * M2 + A2) & MASK64
    h ^= (h >> 32)
    return h & MASK64
```

## Source

- Repository: `BrainVirus/SAINTCON2026-BadgeHack`
- Path: `SAINTCON2026_BADGE_GUIDE.md`
- Commit: `49373526e00e386a447698b4debd95974f020578`
- URL: https://github.com/BrainVirus/SAINTCON2026-BadgeHack/blob/49373526e00e386a447698b4debd95974f020578/SAINTCON2026_BADGE_GUIDE.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
