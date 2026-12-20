# CTF Forensics - Advanced Disk and Memory Techniques - ZFS Forensics (Nullcon 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AFAAE843C2005DA4`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#zfs-forensics-nullcon-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Corrupted ZFS pool image with encrypted dataset.

## Concept

Apply the documented ZFS Forensics (Nullcon 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented ZFS Forensics (Nullcon 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Corrupted ZFS pool image with encrypted dataset.
- ZFS Forensics (Nullcon 2026)

## Tools

python, strings

## Phases

### analysis: Recognize ZFS Forensics (Nullcon 2026)

Corrupted ZFS pool image with encrypted dataset.

### exploitation: ZFS Forensics (Nullcon 2026)

Apply the documented zfs forensics (nullcon 2026) technique with challenge-specific parameters and inspect the result.

```python
def fletcher4(data):
    a = b = c = d = 0
    for i in range(0, len(data), 4):
        a = (a + int.from_bytes(data[i:i+4], 'little')) & 0xffffffff
        b = (b + a) & 0xffffffff
        c = (c + b) & 0xffffffff
        d = (d + c) & 0xffffffff
    return (d << 96) | (c << 64) | (b << 32) | a
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#zfs-forensics-nullcon-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
