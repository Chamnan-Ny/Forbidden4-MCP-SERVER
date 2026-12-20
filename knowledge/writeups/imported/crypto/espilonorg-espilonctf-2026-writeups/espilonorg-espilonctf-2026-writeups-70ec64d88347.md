# Operating Room

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CEE315B029F3FCEA`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: OT/Operating_Room/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/OT/Operating_Room/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** medium

## Description

The operating room at Clinique Sainte-Mika runs on an industrial Modbus-based control system managing HVAC, pressure, O2, ventilation, and lighting. A maintenance backdoor was left in the system by the contractor. Find it. Unlock it. You will need standard Modbus tools to interact with this challenge. Modbus TCP: tcp/:502 Format: <REDACTED_FLAG>

## Concept

The operating room at Clinique Sainte-Mika runs on an industrial Modbus-based control system managing HVAC, pressure, O2, ventilation, and lighting. A maintenance backdoor was left in the system by the contractor. Find it. Unlock it. You will need standard Modbus tools to interact with this challenge. Modbus TCP: tcp/:502 Format: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Operating Room and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Discover the correct unit ID
- Step 2 — Map registers on unit 13
- Step 5 — Read the flag

## Tools

python, tshark, git

## Phases

### recon: Step 1 — Discover the correct unit ID

Default unit ID 1 returns Modbus exceptions. Scan IDs 1-20: Unit ID 13 responds. (Reference to Room 013.)

```python
from pymodbus.client import ModbusTcpClient

client = ModbusTcpClient("")
client.connect()
for uid in range(1, 20):
    r = client.read_holding_registers(0, 1, slave=uid)
    if not r.isError():
        print(f"Unit ID {uid} responds!")
        break
```

**Expected:** returns Modbus exceptions.

### analysis: Step 2 — Map registers on unit 13

Key registers:

```python
regs = client.read_holding_registers(0, 256, slave=13).registers
```

### flag_recovery: Step 5 — Read the flag

After state 6 (complete), read registers 200-215:

```python
regs = client.read_holding_registers(200, 16, slave=13).registers
flag = ""
for val in regs:
    if val == 0:
        break
    flag += chr((val >> 8) & 0xFF) + chr(val & 0xFF)
print(flag)
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `OT/Operating_Room/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/OT/Operating_Room/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
