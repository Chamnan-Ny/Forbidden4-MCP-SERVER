# Cyberia Grid -- Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-436074821A4EC400`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: OT/Cyberia_Grid/solve/solve.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/OT/Cyberia_Grid/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

EtherNet/IP server simulating a PLC at Cyberia nightclub. The controller manages power infrastructure and contains hidden tags with encoded KIDS experiment data. A write-triggered "Psyche Processor" reveals the flag.

## Concept

EtherNet/IP server simulating a PLC at Cyberia nightclub. The controller manages power infrastructure and contains hidden tags with encoded KIDS experiment data. A write-triggered "Psyche Processor" reveals the flag.

## Objective

Reproduce the documented solution for Cyberia Grid -- Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Connect to the EtherNet/IP server on port 44818. List all available tags.
- bash
- Using cpppo client
- python -m cpppo.server.enip.client --address HOST:44818 \
- 'Zone_Main_Power' 'Zone_VIP_Power' 'Zone_Basement_Power' \
- 'Sound_System_dB' 'BPM' 'Lighting_Main[0-7]' \
- 'KIDS_Subject[0-15]' 'Knights_Cipher[0-3]' \
- 'Psyche_Processor[0-3]' 'Psyche_Status' 'Decoded_Output'

## Tools

python

## Phases

### enumeration: 1. Connect and Enumerate Tags

Connect to the EtherNet/IP server on port 44818. List all available tags.

```bash
# Using cpppo client
python -m cpppo.server.enip.client --address HOST:44818 \
    'Zone_Main_Power' 'Zone_VIP_Power' 'Zone_Basement_Power' \
    'Sound_System_dB' 'BPM' 'Lighting_Main[0-7]' \
    'KIDS_Subject[0-15]' 'Knights_Cipher[0-3]' \
    'Psyche_Processor[0-3]' 'Psyche_Status' 'Decoded_Output'
```

### analysis: 5. Activate Psyche Processor

Write [140, 95, 17, 4919] to Psyche_Processor[0-3].

```python
from cpppo.server.enip.get_attribute import proxy_simple as device
with device(host="HOST", port=44818) as via:
    for i, val in enumerate([140, 95, 17, 4919]):
        via.write(via.parameter_substitution(f"Psyche_Processor[{i}]"), val)
```

### flag_recovery: 6. Read Flag

After the PLC scan cycle (~500ms), read Decoded_Output: Also: Knights_Cipher[3] is now populated (0x67 = 'g'), completing the key "Knig" which can also be used to manually XOR-decode KIDS_Subject.

```python
flag = via.read(via.parameter_substitution("Decoded_Output"))
    print(flag)
```

**Expected:** Output: Also: Knights_Cipher[3] is now populated (0x67 = 'g'), completing the key "Knig" which can also be used to manually XOR-decode KIDS_Subject.

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `OT/Cyberia_Grid/solve/solve.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/OT/Cyberia_Grid/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
