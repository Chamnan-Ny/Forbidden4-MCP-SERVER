# Wired SPI Exfil — Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-54CF6BECF7E42769`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: Hardware/Wired_SPI_Exfil/solve/solve.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Wired_SPI_Exfil/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Simulated SPI flash chip from a WIRED-MED module. Standard SPI flash commands are used to read chip contents. A hidden partition not listed in the normal partition table contains the XOR-encrypted flag. The SFDP table has vendor-specific parameters that reveal the hidden sector.

## Concept

SPI flash commands: Standard opcodes (RDID, READ, SFDP) work across most flash chips SFDP: Serial Flash Discoverable Parameters — a standardized way to query flash capabilities. Vendor extensions can hide extra information Hidden partitions: Not all storage areas appear in standard partition tables — manual probing or SFDP analysis reveals them Data at rest encryption: Simple XOR protection on stored secrets

## Objective

Reproduce the documented solution for Wired SPI Exfil — Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steps

## Tools

netcat

## Phases

### analysis: Steps

1. Connect and assert CS: 2. Read chip ID: Returns EF 40 18 = Winbond W25Q128. 3. Read the SFDP table to discover hidden sectors: SFDP header shows 2 parameter tables. Read vendor table at offset 0x80: Vendor data shows a hidden partition at 0x030000 labeled "HIDDEN". 4. Read the hidden partition: Data starts with WIRED_HIDDEN_PARTITION header, followed by encrypted bytes. 5. XOR the encrypted data with key WIRED_SPI to get the flag.

```bash
nc  3500
cs 0
```

**Expected:** tx 9F
...
tx 5A 00 00 00 00
...
tx 5A 00 00 80 00
...
tx 03 03 00 00

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `Hardware/Wired_SPI_Exfil/solve/solve.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Wired_SPI_Exfil/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
