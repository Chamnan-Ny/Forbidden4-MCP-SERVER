# Lain Br34kC0r3 V2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10E1FF0A523FDF91`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: IoT/Lain_Br34kC0r3_V2/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Lain_Br34kC0r3_V2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** hard

## Description

Chapter 2 — Core Analysis After exploring the WIRED-MED therapy module through its UART interface, you successfully dumped the complete flash of the device. This dump contains the bootloader, the partition table, the NVS and the application firmware. Your mission: reverse engineer the ESP32 firmware to extract the encryption keys used to protect patient data, then decrypt the flag stored in the NVS partition. "Close your eyes. Open The Wired. Analyze the core."* TX (read): nc CHALLENGE_HOST 1111 RX (write): nc CHALLENGE_HOST 2222

## Concept

Chapter 2 — Core Analysis After exploring the WIRED-MED therapy module through its UART interface, you successfully dumped the complete flash of the device. This dump contains the bootloader, the partition table, the NVS and the application firmware. Your mission: reverse engineer the ESP32 firmware to extract the encryption keys used to protect patient data, then decrypt the flag stored in the NVS partition. "Close your eyes. Open The Wired. Analyze the core."* TX (read): nc CHALLENGE_HOST 1111 RX (write): nc CHALLENGE_HOST 2222

## Objective

Reproduce the documented solution for Lain Br34kC0r3 V2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Dump the flash
- Step 1 — Dump the flash (command 2)
- Step 1 — Dump the flash (command 3)
- Step 2 — Identify the flash structure

## Tools

netcat, python, strings, binwalk, ghidra, git, pycryptodome

## Phases

### exfiltration: Step 1 — Dump the flash

The dump is sent as base64 between markers: Decode:

```bash
# Terminal 1 — TX (read)
nc  1111 | tee flash_output.txt

# Terminal 2 — RX (write)
echo "dump_flash" | nc  2222
```

### exfiltration: Step 1 — Dump the flash (command 2)

The dump is sent as base64 between markers: Decode:

Documented artifact:
=== BEGIN FLASH DUMP ===

=== END FLASH DUMP ===

### exfiltration: Step 1 — Dump the flash (command 3)

The dump is sent as base64 between markers: Decode:

```python
import base64

with open("flash_output.txt") as f:
    lines = f.readlines()

b64_data = ""
capture = False
for line in lines:
    if "BEGIN FLASH DUMP" in line:
        capture = True
        continue
    if "END FLASH DUMP" in line:
        break
    if capture:
        b64_data += line.strip()

flash = base64.b64decode(b64_data)
with open("flash_dump.bin", "wb") as f:
    f.write(flash)
```

### analysis: Step 2 — Identify the flash structure

Expected structure:

```bash
binwalk flash_dump.bin
```

### analysis: Step 2 — Identify the flash structure (command 2)

Expected structure:

Documented artifact:
0x0000  Padding (0xFF)
0x1000  ESP32 bootloader (magic 0xE9)
0x8000  Partition table
0x9000  NVS partition (24 KiB)
0xF000  PHY init data
0x10000 Application firmware (magic 0xE9)

### exfiltration: Step 3 — Extract and analyze the application firmware

Expected results: For full confirmation: open in Ghidra with Xtensa:LE:32:default architecture, find app_main() → wired_med_crypto_init() → mbedtls_aes_setkey_enc(). The key and IV are passed as arguments pointing into .rodata.

```bash
dd if=flash_dump.bin of=app_firmware.bin bs=1 skip=$((0x10000))
strings -n 10 app_firmware.bin | grep -i "key\|aes\|iv\|wired\|therapy"
```

**Expected:** W1R3D_M3D_TH3R4PY_K3Y_2024_L41N!    # AES-256 key (32 bytes)
L41N_WIRED_IV_01                      # AES IV (16 bytes)
WIRED-MED Therapy Module

### flag_recovery: Step 4 — Get the encrypted flag ciphertext

On the RX port: Returns the ciphertext as a hex string on TX. Alternatively, extract from the NVS partition (namespace wired_med, key encrypted_flag, blob type) using nvs_tool.py from ESP-IDF.

**Expected:** encrypted_data

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `IoT/Lain_Br34kC0r3_V2/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Lain_Br34kC0r3_V2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
