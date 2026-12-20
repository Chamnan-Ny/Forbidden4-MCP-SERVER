# ESP Start — Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5C98967D1F74B6DA`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: ESP/ESP_Start/solve/solve.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/ESP/ESP_Start/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

Flash the provided firmware onto an ESP32. On boot, the device outputs an XOR-encrypted flag along with the XOR key via UART at 115200 baud.

## Concept

ESP32 flashing: esptool.py writes bootloader, partition table, and application at their respective offsets UART monitoring: ESP32 default baud rate is 115200, 8N1 XOR cipher: Simple symmetric cipher — key is broadcast in plaintext here as an intro challenge

## Objective

Reproduce the documented solution for ESP Start — Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2 — Read the UART output
- Step 3 — Decrypt the flag

## Tools

python

## Phases

### analysis: Step 2 — Read the UART output

The device prints:

```bash
screen /dev/ttyUSB0 115200
# Or:
minicom -D /dev/ttyUSB0 -b 115200
```

**Expected:** === Hello ESP ===
System ready.

Encrypted flag: 09 12 19 07 00 0E 07 35 3F 35 7D 3C 38 1E 3D 26 7F 1E 3E 7F 3E 72 34
XOR Key: 4C 41 49 4E

### flag_recovery: Step 3 — Decrypt the flag

XOR key is LAIN (4C 41 49 4E). Apply it cyclically:

```python
enc = bytes([0x09,0x12,0x19,0x07,0x00,0x0E,0x07,0x35,
             0x3F,0x35,0x7D,0x3C,0x38,0x1E,0x3D,0x26,
             0x7F,0x1E,0x3E,0x7F,0x3E,0x72,0x34])
key = b"LAIN"
flag = bytes(b ^ key[i % len(key)] for i, b in enumerate(enc))
print(flag.decode())
# <REDACTED_FLAG>
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `ESP/ESP_Start/solve/solve.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/ESP/ESP_Start/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
