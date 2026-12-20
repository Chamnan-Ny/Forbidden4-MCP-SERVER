# Wired SPI Exfil

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A261DAE04A2BACB2`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: Hardware/Wired_SPI_Exfil/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Wired_SPI_Exfil/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** medium

## Description

A WIRED-MED module's SPI flash chip is accessible via a probe station. Issue standard SPI commands to read the flash contents. SPI Probe: tcp/:3500 Not all partitions are listed. Dig deeper. Format: ESPILON{...}

## Concept

SPI flash commands: Standard opcodes work across most vendors: 0x9F = RDID, 0x03 = READ, 0x5A = SFDP SFDP: Serial Flash Discoverable Parameters standardises capability discovery; vendor-specific extensions can hide extra metadata, including non-standard partition info Hidden partitions: Not all sectors appear in standard partition tables — manual probing or SFDP analysis is required to find them Data at rest XOR: Simple XOR protection on stored secrets is common in embedded firmware; knowing the plaintext structure (header magic bytes) allows key recovery

## Objective

Reproduce the documented solution for Wired SPI Exfil and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2 — Read the chip ID
- Step 3 — Read the SFDP header
- Step 4 — Read the vendor SFDP table
- Step 5 — Read the hidden partition

## Tools

netcat, python, strings, git, dig

## Phases

### analysis: Step 2 — Read the chip ID

Send RDID opcode 0x9F: Response: EF 40 18 — Winbond W25Q128 (128 Mbit SPI flash).

**Expected:** tx 9F

### analysis: Step 3 — Read the SFDP header

SFDP (Serial Flash Discoverable Parameters) reveals flash capabilities. Send SFDP opcode 0x5A with 3-byte address and 1 dummy byte: The SFDP header shows 2 parameter tables. The first is the standard JEDEC table; the second is a vendor-specific table at offset 0x80.

**Expected:** tx 5A 00 00 00 00

### analysis: Step 4 — Read the vendor SFDP table

The vendor table data includes a hidden partition entry: This partition does not appear in the normal partition table.

**Expected:** tx 5A 00 00 80 00
...
Offset: 0x030000
Label:  HIDDEN
Size:   4096 bytes

### analysis: Step 5 — Read the hidden partition

Use the READ opcode 0x03 with 3-byte address: The response starts with the ASCII header WIRED_HIDDEN_PARTITION followed by XOR-encrypted bytes.

**Expected:** tx 03 03 00 00

### flag_recovery: Step 6 — Decrypt the flag

The data is XOR'd with the repeating key WIRED_SPI:

```python
# data_hex = hex bytes from the tx read response after the header
key = b"WIRED_SPI"
encrypted = bytes.fromhex("...")  # from response
flag = bytes(b ^ key[i % len(key)] for i, b in enumerate(encrypted))
print(flag.rstrip(b'\x00').decode())
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `Hardware/Wired_SPI_Exfil/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Wired_SPI_Exfil/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
