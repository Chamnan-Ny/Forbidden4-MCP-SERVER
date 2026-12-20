# Nurse Call

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9F0A4FB3D4C3C026`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: IoT/Nurse_Call/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Nurse_Call/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** easy

## Description

You gain access to the maintenance terminal of the patient call system at Clinique Sainte-Mika. The system reports phantom calls coming from a sealed room. The previous technician did not finish his investigation. His session was left open. Explore the logs, understand the anomaly, and find what hides in Room 013. Terminal: tcp/:1337 Format: <REDACTED_FLAG>

## Concept

You gain access to the maintenance terminal of the patient call system at Clinique Sainte-Mika. The system reports phantom calls coming from a sealed room. The previous technician did not finish his investigation. His session was left open. Explore the logs, understand the anomaly, and find what hides in Room 013. Terminal: tcp/:1337 Format: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Nurse Call and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2 — Read the call log
- Step 3 — Decode the payload
- Step 4 — Confirm in the network log
- Step 5 — Read the maintenance log for the command syntax

## Tools

netcat, python, git

## Phases

### analysis: Step 2 — Read the call log

The log shows repeated phantom calls from Room 013. The last line:

```bash
cat logs/appels.log
```

**Expected:** [ALERT] Room 013 — unknown payload: 0x4c41494e

### exploitation: Step 3 — Decode the payload

Or: 0x4C = L, 0x41 = A, 0x49 = I, 0x4E = N → LAIN

```python
bytes.fromhex("4c41494e").decode()  # 'LAIN'
```

### analysis: Step 4 — Confirm in the network log

Contains: 0x4c41494e -> ASCII: "LAIN"

```bash
cat logs/reseau.log
```

### analysis: Step 5 — Read the maintenance log for the command syntax

The previous technician wrote: *"Use reveil.sh --id with the payload ID."* Optionally: Shows exact syntax: reveil.sh --id

```bash
cat logs/maintenance.log
```

**Expected:** Shows exact syntax: reveil.

### analysis: Step 5 — Read the maintenance log for the command syntax (command 2)

The previous technician wrote: *"Use reveil.sh --id with the payload ID."* Optionally: Shows exact syntax: reveil.sh --id

```bash
cat config/navi-care.conf
```

**Expected:** Shows exact syntax: reveil.

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `IoT/Nurse_Call/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Nurse_Call/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
