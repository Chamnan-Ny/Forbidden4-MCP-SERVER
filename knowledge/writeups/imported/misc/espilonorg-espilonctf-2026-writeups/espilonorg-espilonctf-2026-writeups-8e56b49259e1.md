# Tachibana SCADA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-426B3AD057F218B1`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: OT/Tachibana_SCADA/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/OT/Tachibana_SCADA/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

After the KIDS incident, forensic investigators found an OPC-UA server still running on the isolated SCADA segment at Tachibana General Laboratories. The server allows anonymous connections. Beneath the standard industrial data, there is a hidden namespace registered by Eiri Masami before his termination. Browse the address space. Find the hidden namespace. There is a method that was never meant to be called. OPC-UA Binary: tcp/:4840 Format: <REDACTED_FLAG>

## Concept

After the KIDS incident, forensic investigators found an OPC-UA server still running on the isolated SCADA segment at Tachibana General Laboratories. The server allows anonymous connections. Beneath the standard industrial data, there is a hidden namespace registered by Eiri Masami before his termination. Browse the address space. Find the hidden namespace. There is a method that was never meant to be called. OPC-UA Binary: tcp/:4840 Format: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Tachibana SCADA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 5 — Derive credentials

## Tools

python, git

## Phases

### analysis: Step 5 — Derive credentials

username: eiri — from the namespace URI urn:tachibana:eiri:kids key_hash: SHA-256 of the project name, truncated to 16 bytes

```python
import hashlib

# Project name = "KIDS" — from the namespace path urn:tachibana:eiri:kids
key_hash = hashlib.sha256(b"KIDS").digest()[:16]
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `OT/Tachibana_SCADA/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/OT/Tachibana_SCADA/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
