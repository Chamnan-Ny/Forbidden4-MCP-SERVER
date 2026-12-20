# CTF Forensics - Disk Recovery and Extraction Patterns - Corrupted ZIP Repair via Header Field Manipulation (PlaidCTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4A5677C3667CEF14`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#corrupted-zip-repair-via-header-field-manipulation-plaidctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

ZIP archives with corrupted filename length fields can be repaired by hex-editing both the Local File Header and Central Directory Entry.

## Concept

Apply the documented Corrupted ZIP Repair via Header Field Manipulation (PlaidCTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Corrupted ZIP Repair via Header Field Manipulation (PlaidCTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- ZIP archives with corrupted filename length fields can be repaired by hex-editing both the Local File Header and Central Directory Entry.
- Corrupted ZIP Repair via Header Field Manipulation (PlaidCTF 2017)

## Tools

python, file

## Phases

### analysis: Recognize Corrupted ZIP Repair via Header Field Manipulation (PlaidCTF 2017)

ZIP archives with corrupted filename length fields can be repaired by hex-editing both the Local File Header and Central Directory Entry.

### exploitation: Corrupted ZIP Repair via Header Field Manipulation (PlaidCTF 2017)

Apply the documented corrupted zip repair via header field manipulation (plaidctf 2017) technique with challenge-specific parameters and inspect the result.

```python
# ZIP Local File Header format (at offset 0x04 from PK\x03\x04):
# Offset 26: filename length (2 bytes, little-endian)
# ZIP Central Directory Entry (at PK\x01\x02):
# Offset 28: filename length (2 bytes, little-endian)

# Fix: set both filename lengths to actual filename size
import struct
with open('broken.zip', 'rb') as f:
    data = bytearray(f.read())

# Find and fix Local File Header filename length
lfh = data.index(b'PK\x03\x04')
struct.pack_into('<H', data, lfh + 26, 8)  # set to 8 bytes

# Find and fix Central Directory filename length
cde = data.index(b'PK\x01\x02')
struct.pack_into('<H', data, cde + 28, 8)  # must match

# Write fixed bytes as filename
data[lfh+30:lfh+38] = b'flag.txt'

with open('fixed.zip', 'wb') as f:
    f.write(data)

# Alternative: brute-force deflate at candidate offsets
import zlib
with open('broken.zip', 'rb') as f:
    raw = f.read()
for offset in range(0x1E, 0x100):
    try:
        result = zlib.decompress(raw[offset:], -15)
        print(f"Offset {offset:#x}: {result}")
        break
    except zlib.error:
        continue
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#corrupted-zip-repair-via-header-field-manipulation-plaidctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
