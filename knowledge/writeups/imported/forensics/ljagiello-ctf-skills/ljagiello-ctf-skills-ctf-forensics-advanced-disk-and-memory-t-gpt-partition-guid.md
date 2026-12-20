# CTF Forensics - Advanced Disk and Memory Techniques - GPT Partition GUID Data Encoding (VuwCTF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1FD622F6FC016282`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#gpt-partition-guid-data-encoding-vuwctf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Undercut): "LLMs only" + "undercut" → not AI GPT, but GUID Partition Table.

## Concept

Apply the documented GPT Partition GUID Data Encoding (VuwCTF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented GPT Partition GUID Data Encoding (VuwCTF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Undercut): "LLMs only" + "undercut" → not AI GPT, but GUID Partition Table.
- GPT Partition GUID Data Encoding (VuwCTF 2025)

## Tools

python, file

## Phases

### analysis: Recognize GPT Partition GUID Data Encoding (VuwCTF 2025)

(Undercut): "LLMs only" + "undercut" → not AI GPT, but GUID Partition Table.

### exploitation: GPT Partition GUID Data Encoding (VuwCTF 2025)

Apply the documented gpt partition guid data encoding (vuwctf 2025) technique with challenge-specific parameters and inspect the result.

```bash
# Parse GPT partition table
gdisk -l image.img
# Or with Python:
python3 -c "
import struct
data = open('image.img','rb').read()
# GPT header at LBA 1 (offset 512)
# Partition entries start at LBA 2 (offset 1024)
# Each entry is 128 bytes, GUID at offset 16 (16 bytes)
for i in range(128):
    entry = data[1024 + i*128 : 1024 + (i+1)*128]
    guid = entry[16:32]
    if guid != b'\x00'*16:
        print(f'Partition {i}: {guid.hex()}')
"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#gpt-partition-guid-data-encoding-vuwctf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
