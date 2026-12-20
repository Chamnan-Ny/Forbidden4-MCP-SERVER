# CTF Forensics - 3D Printing / CAD File Forensics - PrusaSlicer Binary G-code (.g / .bgcode)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F7FEE9DE260B6F59`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/3d-printing.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/3d-printing.md#prusaslicer-binary-g-code-g-bgcode
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

File magic: GCDE (4 bytes)

## Concept

Apply the documented PrusaSlicer Binary G-code (.g / .bgcode) technique when a challenge shows the same pattern.

## Objective

Apply the documented PrusaSlicer Binary G-code (.g / .bgcode) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- File magic: GCDE (4 bytes)
- PrusaSlicer Binary G-code (.g / .bgcode)

## Tools

python, file

## Phases

### analysis: Recognize PrusaSlicer Binary G-code (.g / .bgcode)

File magic: GCDE (4 bytes)

### exploitation: PrusaSlicer Binary G-code (.g / .bgcode)

Apply the documented prusaslicer binary g-code (.g / .bgcode) technique with challenge-specific parameters and inspect the result.

**Expected:** Header: "GCDE"(4) + version(4) + checksum_type(2)
Blocks: [type(2) + compression(2) + uncompressed_size(4)
         + compressed_size(4) if compressed
         + type-specific fields
         + data + CRC32(4)]

### analysis: PrusaSlicer Binary G-code (.g / .bgcode) (implementation 2)

Apply the documented prusaslicer binary g-code (.g / .bgcode) technique with challenge-specific parameters and inspect the result.

```python
import struct, zlib
import heatshrink2  # pip install heatshrink2

with open('file.g', 'rb') as f:
    data = f.read()

pos = 10  # After header
while pos < len(data) - 8:
    block_type = struct.unpack('<H', data[pos:pos+2])[0]
    compression = struct.unpack('<H', data[pos+2:pos+4])[0]
    uncompressed_size = struct.unpack('<I', data[pos+4:pos+8])[0]
    pos += 8
    if compression != 0:
        compressed_size = struct.unpack('<I', data[pos:pos+4])[0]
        pos += 4
    else:
        compressed_size = uncompressed_size
    # Type-specific extra header fields
    if block_type in [0,1,2,3,4]:
        pos += 2  # encoding field
    elif block_type == 5:
        pos += 6  # format + width + height
    block_data = data[pos:pos+compressed_size]
    pos += compressed_size + 4  # data + CRC32

    if block_type == 1:  # GCode block
        if compression == 3:  # Heatshrink 12/4
            gcode = heatshrink2.decompress(block_data, window_sz2=12, lookahead_sz2=4)
        elif compression == 1:  # Deflate (zlib)
            gcode = zlib.decompress(block_data)
        # Search gcode for hidden comments/flags
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/3d-printing.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/3d-printing.md#prusaslicer-binary-g-code-g-bgcode

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
