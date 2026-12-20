# ESP Start

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-984A52CA2E37BBE9`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: ESP/ESP_Start/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/ESP/ESP_Start/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** easy

## Description

Welcome to the ESP category. Flash this firmware onto an ESP32 and connect to the UART console at 115200 baud. The device outputs something on boot. Decode it. Format: <REDACTED_FLAG>

## Concept

ESP32 flashing: esptool.py writes bootloader, partition table, and application binary at their respective flash offsets (0x1000, 0x8000, 0x10000). UART monitoring: ESP32 default baud rate is 115200 baud, 8N1, no parity. XOR cipher: The key LAIN is broadcast in plaintext — trivial for an intro challenge; the real-world lesson is that hardcoded keys in .rodata are easily extracted with strings.

## Objective

Reproduce the documented solution for ESP Start and recover the flag.

## Prerequisites

- Install: pip install esptool

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Flash the firmware
- Step 1 — Flash the firmware (command 2)
- Step 2 — Connect to the UART console
- Step 3 — Identify the XOR key

## Tools

python, strings, git

## Phases

### analysis: Step 1 — Flash the firmware

Install esptool and flash all three binary files at their correct offsets: On Linux, add your user to the dialout group first if you get a permission error:

```bash
pip install esptool

esptool.py --chip esp32 --port /dev/ttyUSB0 --baud 460800 write_flash -z \
    0x1000  bootloader.bin \
    0x8000  partition-table.bin \
    0x10000 hello-espilon.bin
```

### analysis: Step 1 — Flash the firmware (command 2)

Install esptool and flash all three binary files at their correct offsets: On Linux, add your user to the dialout group first if you get a permission error:

```bash
sudo usermod -a -G dialout $USER
```

### analysis: Step 2 — Connect to the UART console

Open a serial terminal at 115200 baud: Press the RESET button on the ESP32. The boot output appears:

```bash
screen /dev/ttyUSB0 115200
# or
minicom -D /dev/ttyUSB0 -b 115200
```

**Expected:** === Hello ESP ===
System ready.

Encrypted flag: 09 12 19 07 00 0E 07 35 3F 35 7D 3C 38 1E 3D 26 7F 1E 3E 7F 3E 72 34
XOR Key: 4C 41 49 4E

### analysis: Step 3 — Identify the XOR key

Convert the key bytes 4C 41 49 4E to ASCII: Key = LAIN (the protagonist of the series).

Documented artifact:
0x4C = 'L'
0x41 = 'A'
0x49 = 'I'
0x4E = 'N'

### flag_recovery: Step 4 — Decrypt the flag

Apply the key cyclically to each byte of the encrypted output: Output: <REDACTED_FLAG>

```python
enc = bytes([
    0x09, 0x12, 0x19, 0x07, 0x00, 0x0E, 0x07, 0x35,
    0x3F, 0x35, 0x7D, 0x3C, 0x38, 0x1E, 0x3D, 0x26,
    0x7F, 0x1E, 0x3E, 0x7F, 0x3E, 0x72, 0x34
])
key = b"LAIN"
flag = bytes(b ^ key[i % len(key)] for i, b in enumerate(enc))
print(flag.decode())
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `ESP/ESP_Start/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/ESP/ESP_Start/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
