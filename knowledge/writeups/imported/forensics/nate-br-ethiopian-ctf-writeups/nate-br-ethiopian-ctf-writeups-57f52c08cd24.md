# Jebena Junction — Modbus OT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1C7C85AE872F04D9`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/EACAS/forensics/Jebena Junction — Modbus OT.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/Jebena%20Junction%20—%20Modbus%20OT.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** EACAS
**Difficulty:** 

## Description

The Gera Highland Coffee Cooperative exports some of the finest washed Yirgacheffe lots in the region — but their last shipment to Hamburg was rejected at customs. The beans had spoiled in storage, even though the warehouse's climate control logs showed a steady 19°C and 58% humidity the entire time. Something doesn't add up. The cooperative's lone IT contractor pulled a capture from the OT network switch the week before the shipment failed... The warehouse's PLC polls a humidity/temperature RTU over Modbus TCP every few seconds — that's normal, expected traffic. But somewhere in this capture, a host that has no business talking Modbus to that RTU sends it instructions it shouldn't be able to send. Find that host. Find what it wrote. Reconstruct what it was hiding in plain sight. Files: jebena_junction.pcap (64 packets, 5.4 KB)

## Concept

The Gera Highland Coffee Cooperative exports some of the finest washed Yirgacheffe lots in the region — but their last shipment to Hamburg was rejected at customs. The beans had spoiled in storage, even though the warehouse's climate control logs showed a steady 19°C and 58% humidity the entire time. Something doesn't add up. The cooperative's lone IT contractor pulled a capture from the OT network switch the week before the shipment failed... The warehouse's PLC polls a humidity/temperature RTU over Modbus TCP every few seconds — that's normal, expected traffic. But somewhere in this capture, a host that has no business talking Modbus to that RTU sends it instructions it shouldn't be able to send. Find that host. Find what it wrote. Reconstruct what it was hiding in plain sight. Files: jebena_junction.pcap (64 packets, 5.4 KB)

## Objective

Reproduce the documented solution for Jebena Junction — Modbus OT and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 4. Decode ROT13
- Flag

## Tools

strings

## Phases

### exploitation: 4. Decode ROT13

Each letter is ROT13-ciphered (a common obfuscation to evade simple strings scans): Result: [REDACTED] Which reads: *"modbus has no auth beware"*

**Expected:** R→E, N→A, P→C, N→A, F→S, z→m, q→d, o→b, h→u, u→h, a→n, g→t, o→b, j→w, e→r

### flag_recovery: Flag

The attacker exploited Modbus TCP's complete lack of authentication — any host on the network can write to any register. They wrote ROT13-encoded data into the RTU's registers, hiding the message in plain sight among legitimate SCADA traffic.

**Expected:** [REDACTED]

## Lessons Learned

- Modbus TCP has no authentication — any host on the network can write to any register; function code 16 (Write Multiple Registers) from an unknown host is a red flag in an OT capture.
- ROT13 obfuscation evades naive strings scans while remaining trivially reversible.
- 16-bit register values interpreted as big-endian byte pairs decode to ASCII text.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/EACAS/forensics/Jebena Junction — Modbus OT.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/Jebena%20Junction%20—%20Modbus%20OT.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
