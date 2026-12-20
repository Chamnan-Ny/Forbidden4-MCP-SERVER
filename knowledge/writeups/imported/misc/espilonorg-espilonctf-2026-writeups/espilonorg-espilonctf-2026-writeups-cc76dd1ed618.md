# Serial Experimental 00 -- Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EDEA3FC1A0EB6274`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: Hardware/Serial_Experimental_00/solve/solve.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Serial_Experimental_00/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

The challenge provides a split UART interface: TX (read): 1111 RX (write): 2222 Goal: recover token and run unlock .

## Concept

The challenge provides a split UART interface: TX (read): 1111 RX (write): 2222 Goal: recover token and run unlock .

## Objective

Reproduce the documented solution for Serial Experimental 00 -- Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steps

## Tools

netcat

## Phases

### analysis: Steps

1. Open both channels: 2. Query diagnostics from RX: 3. Recover fragments: frag_a_hex=4c41494e -> LAIN frag_b_xor_hex=4056415a525f with xor_key=0x13 -> SERIAL frag_c_hex=3030 -> 00 4. Build token: <REDACTED_SECRET> 5. Unlock: 6. Flag is returned on TX.

```bash
nc  1111
nc  2222
```

**Expected:** diag.uart
diag.eeprom
diag.order
...
unlock LAIN-SERIAL-00

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `Hardware/Serial_Experimental_00/solve/solve.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Serial_Experimental_00/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
