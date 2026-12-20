# NAVI I2C Sniff

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6C4F4DFD1CC39501`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: Hardware/NAVI_I2C_Sniff/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/NAVI_I2C_Sniff/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** medium

## Description

You have gained access to the I2C bus inside Lain's NAVI computer. Multiple devices are connected: an EEPROM, a temperature sensor, and a cryptographic IC. Scan the bus, probe each device, and recover the encrypted secret. I2C Bus: tcp/:3300 Format: ESPILON{...}

## Concept

I2C bus scanning: Enumerate devices by probing every 7-bit address (0x00–0x7F) Multi-device interaction: Data from one device (temp sensor hint) unlocks another (crypto IC) Access control: The crypto IC requires an unlock sequence before revealing its key register XOR encryption: Simple symmetric cipher used for data at rest in EEPROM

## Objective

Reproduce the documented solution for NAVI I2C Sniff and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2 — Scan the bus
- Step 3 — Read the temperature sensor's hidden register
- Step 4 — Try reading the crypto IC (locked)
- Step 5 — Unlock the crypto IC

## Tools

netcat, python, git

## Phases

### recon: Step 2 — Scan the bus

Discovers three devices:

**Expected:** scan
...
I2C Address 0x50  [EEPROM]
I2C Address 0x48  [Temperature Sensor]
I2C Address 0x60  [Crypto IC]

### analysis: Step 3 — Read the temperature sensor's hidden register

Returns: key@0x60:0x10 — a hint pointing to register 0x10 of the crypto IC at address 0x60.

**Expected:** read 0x48 0x07 16

### analysis: Step 4 — Try reading the crypto IC (locked)

Returns all zeros — the IC is locked. Check the lock status register: Returns 0x01 (locked).

**Expected:** read 0x60 0x10 32
...
read 0x60 0x00 1

### analysis: Step 5 — Unlock the crypto IC

Send the unlock code 0xA5 to the control register:

**Expected:** write 0x60 0x00 0xA5

### analysis: Step 6 — Read the XOR key

Now returns the actual 32-byte key: NAVI_WIRED_I2C_CRYPTO_KEY_2024!!

**Expected:** read 0x60 0x10 32

### analysis: Step 7 — Read the EEPROM

Returns XOR-encrypted data as a hex string.

**Expected:** read 0x50 0x00 64

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `Hardware/NAVI_I2C_Sniff/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/NAVI_I2C_Sniff/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
