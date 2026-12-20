# NAVI I2C Sniff — Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D6B5167975262C78`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: Hardware/NAVI_I2C_Sniff/solve/solve.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/NAVI_I2C_Sniff/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Simulated I2C bus with 3 devices on Lain's NAVI computer. The EEPROM holds an XOR-encrypted flag, the crypto IC holds the key (but is locked), and the temp sensor has a hint.

## Concept

I2C bus scanning: Enumerate devices by sending start conditions to all 7-bit addresses Multi-device interaction: Information from one device unlocks another Access control: The crypto IC requires an unlock sequence before revealing the key XOR encryption: Simple symmetric cipher used for data at rest in EEPROM

## Objective

Reproduce the documented solution for NAVI I2C Sniff — Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steps

## Tools

netcat

## Phases

### analysis: Steps

1. Connect: 2. Scan the bus: Finds 3 devices: 0x50 (EEPROM), 0x48 (Temp), 0x60 (Crypto IC). 3. Read the temp sensor's hidden register: Returns key@0x60:0x10 — hint pointing to crypto IC register 0x10. 4. Try reading the crypto key: Returns all zeros — the IC is locked. 5. Check lock status and unlock: 6. Read the XOR key: Now returns the actual key: NAVI_WIRED_I2C_CRYPTO_KEY_2024!! 7. Read the EEPROM: Returns XOR-encrypted data. 8. XOR decrypt EEPROM data with the key to get the flag.

```bash
nc  3300
```

**Expected:** scan
...
read 0x48 0x07 16
...
read 0x60 0x10 32
...
read 0x60 0x00 1       # Returns 0x01 (locked)
write 0x60 0x00 0xA5   # Unlock code
...
read 0x60 0x10 32
...
read 0x50 0x00 64

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `Hardware/NAVI_I2C_Sniff/solve/solve.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/NAVI_I2C_Sniff/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
