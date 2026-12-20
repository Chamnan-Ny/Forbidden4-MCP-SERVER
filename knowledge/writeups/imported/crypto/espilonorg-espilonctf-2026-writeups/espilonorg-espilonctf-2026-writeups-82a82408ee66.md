# Schumann Resonance

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B4A4DF87E8DFF536`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: OT/Schumann_Resonance/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/OT/Schumann_Resonance/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** medium

## Description

The building management system at Tachibana General Laboratories runs BACnet/IP for environmental monitoring. Sub-basement 7 was decommissioned years ago, but its BACnet device is still broadcasting. The device description mentions "Schumann Monitoring Station." Some objects carry unusual properties. Enumerate the device. Read every property. The resonance frequency holds the key. BACnet/IP: udp/:47808 Format: <REDACTED_FLAG>

## Concept

BACnet device instance 783 = 7.83 × 100 — the Schumann resonance frequency (7.83 Hz) AnalogInput:4 description "PROTOCOL_SEVEN_CARRIER" is a lore reference and key derivation hint BACnet has no authentication — ReadProperty/WriteProperty work without credentials Two solve paths: manual fragment decode OR write the magic value and read the result

## Objective

Reproduce the documented solution for Schumann Resonance and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Device discovery
- Step 4 — Decode fragments (manual path)
- Step 5 — Activate (alternative path)
- Step 5 — Activate (alternative path) (command 2)

## Tools

python, strings, git, whois

## Phases

### recon: Step 1 — Device discovery

Send a BACnet WhoIs broadcast to port 47808: Device instance 783 → 7.83 Hz → Schumann Resonance.

```python
import BAC0

bacnet = BAC0.lite(ip="/24")
bacnet.whois()
# → Device:783 "Tachibana-ENV-SB7"
```

### exploitation: Step 4 — Decode fragments (manual path)

Read the description property of each Fragment AnalogValue:

```python
fragments = []
for i in range(7):
    desc = bacnet.read(f"783 analogValue {11+i} description")
    enc = bytes.fromhex(desc)
    key = (0x07, 0x83)
    dec = bytes(b ^ key[j % 2] for j, b in enumerate(enc))
    fragments.append(dec.decode())

flag = "".join(fragments)
print(flag)
```

### analysis: Step 5 — Activate (alternative path)

Write the Schumann frequency to AnalogValue:10: This sets BinaryValue:100 (Resonance_Lock) to active and writes the flag to CharStringValue:200 (Research_Log). Read the flag:

```python
bacnet.write(f"783 analogValue 10 presentValue 7.83")
```

### analysis: Step 5 — Activate (alternative path) (command 2)

Write the Schumann frequency to AnalogValue:10: This sets BinaryValue:100 (Resonance_Lock) to active and writes the flag to CharStringValue:200 (Research_Log). Read the flag:

```python
flag = bacnet.read(f"783 characterstringValue 200 presentValue")
print(flag)
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `OT/Schumann_Resonance/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/OT/Schumann_Resonance/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
