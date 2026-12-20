# Protocol Seven -- Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F4E6F96D2DAFE44B`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: OT/Protocol_Seven/solve/solve.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/OT/Protocol_Seven/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

Multi-protocol challenge requiring cross-referencing three OT protocols. Eiri Masami distributed Protocol Seven's components across BACnet, OPC-UA, and EtherNet/IP. Players must extract data from all three and combine them to decrypt the flag.

## Concept

Multi-protocol challenge requiring cross-referencing three OT protocols. Eiri Masami distributed Protocol Seven's components across BACnet, OPC-UA, and EtherNet/IP. Players must extract data from all three and combine them to decrypt the flag.

## Objective

Reproduce the documented solution for Protocol Seven -- Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Layer 1 -- BACnet Key Extraction

## Tools

python, whois

## Phases

### exfiltration: 2. Layer 1 -- BACnet Key Extraction

Send WhoIs to port 47809 → IAm from device 7777. Read object-list: 8 AnalogValue objects named Harmonic_0 through Harmonic_7. Read the device description: "Key Harmonic Array -- integer components matter" Read presentValue of each harmonic: XOR key = Eiri_Key (8 bytes)

Documented artifact:
Harmonic_0 = 69.14  -> int(69)  = 'E'
Harmonic_1 = 105.92 -> int(105) = 'i'
Harmonic_2 = 114.37 -> int(114) = 'r'
Harmonic_3 = 105.68 -> int(105) = 'i'
Harmonic_4 = 95.44  -> int(95)  = '_'
Harmonic_5 = 75.81  -> int(75)  = 'K'
Harmonic_6 = 101.22 -> int(101) = 'e'
Harmonic_7 = 121.55 -> int(121) = 'y'

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `OT/Protocol_Seven/solve/solve.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/OT/Protocol_Seven/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
