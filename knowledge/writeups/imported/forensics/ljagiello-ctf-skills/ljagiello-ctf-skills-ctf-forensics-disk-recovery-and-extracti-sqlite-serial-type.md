# CTF Forensics - Disk Recovery and Extraction Patterns - SQLite Serial-Type Byte Forensics (RITSEC 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8105E791B2EA9DF6`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#sqlite-serial-type-byte-forensics-ritsec-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Two near-identical SQLite files differ only in selected bytes. SQLite records encode each column with a "serial type" varint that both describes the type and carries the length (types ≥13 mean strings, length (type - 13) / 2). Walk the records, locate the changed serial-type bytes between versions, and read the adjacent text payload to recover hidden characters.

## Concept

Apply the documented SQLite Serial-Type Byte Forensics (RITSEC 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented SQLite Serial-Type Byte Forensics (RITSEC 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Two near-identical SQLite files differ only in selected bytes. SQLite records encode each column with a "serial type" varint that both describes the type and carries the length (ty
- SQLite Serial-Type Byte Forensics (RITSEC 2018)

## Tools

python, strings

## Phases

### analysis: Recognize SQLite Serial-Type Byte Forensics (RITSEC 2018)

Two near-identical SQLite files differ only in selected bytes. SQLite records encode each column with a "serial type" varint that both describes the type and carries the length (types ≥13 mean strings, length (type - 13) / 2). Walk the records, locate the changed serial-type bytes between versions, and read the adjacent text payload to recover hidden characters.

### exploitation: SQLite Serial-Type Byte Forensics (RITSEC 2018)

Apply the documented sqlite serial-type byte forensics (ritsec 2018) technique with challenge-specific parameters and inspect the result.

```python
def extract_hidden(path):
    with open(path, 'rb') as f: db = f.read()
    offsets = [0x892, 0xBA5, 0xE13]   # diff the two files first
    return bytes(db[off] for off in offsets)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#sqlite-serial-type-byte-forensics-ritsec-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
