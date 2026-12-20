# CTF Forensics - Advanced Disk and Memory Techniques - Minidump ISO 9660 Recovery + XOR Key (srdnlenCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB28E67700C3527B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#minidump-iso-9660-recovery-xor-key-srdnlenctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Trilogy of Death Vol II: The Legendary Armory): Two relics in volatile memory (minidump) must be XORed; ISO 9660 directory entries in memory fragments point to hidden data.

## Concept

Apply the documented Minidump ISO 9660 Recovery + XOR Key (srdnlenCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Minidump ISO 9660 Recovery + XOR Key (srdnlenCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Trilogy of Death Vol II: The Legendary Armory): Two relics in volatile memory (minidump) must be XORed; ISO 9660 directory entries in memory fragments point to hidden data.
- Minidump ISO 9660 Recovery + XOR Key (srdnlenCTF 2026)

## Tools

python, file

## Phases

### analysis: Recognize Minidump ISO 9660 Recovery + XOR Key (srdnlenCTF 2026)

(Trilogy of Death Vol II: The Legendary Armory): Two relics in volatile memory (minidump) must be XORed; ISO 9660 directory entries in memory fragments point to hidden data.

### exploitation: Minidump ISO 9660 Recovery + XOR Key (srdnlenCTF 2026)

Apply the documented minidump iso 9660 recovery + xor key (srdnlenctf 2026) technique with challenge-specific parameters and inspect the result.

```python
import struct, zlib

pos = 0
files = {}
while True:
    off = dec.find(b"PK\x03\x04", pos)
    if off < 0:
        break
    (ver, flag, method, _, _, crc, csize, usize, nlen, xlen) = struct.unpack_from(
        "<HHHHHIIIHH", dec, off + 4)
    name = dec[off + 30:off + 30 + nlen].decode()
    data_off = off + 30 + nlen + xlen
    comp = dec[data_off:data_off + csize]
    if method == 8:  # Deflate
        raw = zlib.decompress(comp, -15)
    else:
        raw = comp
    files[name] = raw
    pos = data_off + csize
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#minidump-iso-9660-recovery-xor-key-srdnlenctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
