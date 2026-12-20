# CTF Forensics - Disk Recovery and Extraction Patterns - Anti-Carving via Null Byte Interleaving (BSidesSF 2024)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6738A9EC712A5FC0`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#anti-carving-via-null-byte-interleaving-bsidessf-2024
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** CTF Skills
**Difficulty:** 

## Description

s. Null byte interleaving doubles the file size — compare actual size vs expected size as a detection heuristic.

## Concept

Apply the documented Anti-Carving via Null Byte Interleaving (BSidesSF 2024) technique when a challenge shows the same pattern.

## Objective

Apply the documented Anti-Carving via Null Byte Interleaving (BSidesSF 2024) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- s. Null byte interleaving doubles the file size — compare actual size vs expected size as a detection heuristic.
- Anti-Carving via Null Byte Interleaving (BSidesSF 2024)

## Tools

python, file, binwalk, foremost

## Phases

### analysis: Recognize Anti-Carving via Null Byte Interleaving (BSidesSF 2024)

s. Null byte interleaving doubles the file size — compare actual size vs expected size as a detection heuristic.

### exploitation: Anti-Carving via Null Byte Interleaving (BSidesSF 2024)

Apply the documented anti-carving via null byte interleaving (bsidessf 2024) technique with challenge-specific parameters and inspect the result.

```bash
# XFS: find file extents
xfs_db -r disk.img -c 'inode ' -c 'print'
# Extract extent data
dd if=disk.img bs=4096 skip= count= of=raw.bin
```

### analysis: Anti-Carving via Null Byte Interleaving (BSidesSF 2024) (implementation 2)

Apply the documented anti-carving via null byte interleaving (bsidessf 2024) technique with challenge-specific parameters and inspect the result.

```python
with open('raw.bin', 'rb') as f:
    data = f.read()
# Remove null bytes at odd positions
cleaned = bytes(data[i] for i in range(0, len(data), 2))
with open('recovered.png', 'wb') as f:
    f.write(cleaned)
```

### analysis: Anti-Carving via Null Byte Interleaving (BSidesSF 2024) (implementation 3)

Apply the documented anti-carving via null byte interleaving (bsidessf 2024) technique with challenge-specific parameters and inspect the result.

```perl
# Perl one-liner equivalent
perl -0777 -pe 's/(.)./\1/gs' raw.bin > recovered.png
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#anti-carving-via-null-byte-interleaving-bsidessf-2024

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
