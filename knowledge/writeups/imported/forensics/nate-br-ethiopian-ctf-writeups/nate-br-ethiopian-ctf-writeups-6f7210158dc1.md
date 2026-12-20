# The Emperor's ማህተም — PNG Structure Carving

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DF2BCA3F05C663E1`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: ADWA CTF/forensics/The Emperor's ማህተም — PNG Structure Carving.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/ADWA%20CTF/forensics/The%20Emperor's%20ማህተም%20—%20PNG%20Structure%20Carving.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** ADWA CTF
**Difficulty:** 

## Description

The challenge presents a PNG image depicting the Ethiopian Imperial tricolor (Green, Gold, Red) inscribed with the historical motto: IMPERIAL SEAL OF ETHIOPIA MOA ANBESSA ZE'IMNEGEDE YIHUDA (Conquering Lion of the Tribe of Judah) BATTLE OF ADWA - YEKATIT 1888 EMPEROR MENELIK II Visual inspection and typical LSB extraction yield no obvious payload. The challenge prompt points to inspecting the underlying file structure rather than pixel values alone.

## Concept

The challenge presents a PNG image depicting the Ethiopian Imperial tricolor (Green, Gold, Red) inscribed with the historical motto: IMPERIAL SEAL OF ETHIOPIA MOA ANBESSA ZE'IMNEGEDE YIHUDA (Conquering Lion of the Tribe of Judah) BATTLE OF ADWA - YEKATIT 1888 EMPEROR MENELIK II Visual inspection and typical LSB extraction yield no obvious payload. The challenge prompt points to inspecting the underlying file structure rather than pixel values alone.

## Objective

Reproduce the documented solution for The Emperor's ማህተም — PNG Structure Carving and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Basic Inspection
- 2. PNG Chunk Structure Verification
- Recovered Imperial Proclamation

## Tools

python, file, binwalk

## Phases

### analysis: 1. Basic Inspection

Checking file type and dimensions: The file size is exactly 7,500 bytes.

```bash
file seal.png
seal.png: PNG image data, 400 x 400, 8-bit/color RGB, non-interlaced
ls -l seal.png
-rw-r--r-- 1 nate nate 7500 Nov 14 23:54 seal.png
```

### analysis: 2. PNG Chunk Structure Verification

A valid PNG stream consists of an 8-byte signature (\x89PNG\r\n\x1a\n) followed by a series of chunks. Each chunk has: Length: 4 bytes (big-endian integer) Type: 4 ASCII bytes (e.g., IHDR, IDAT, IEND) Data: *Length* bytes CRC: 4 bytes The standard requires the file stream to terminate with an IEND chunk (0 bytes length, type IEND, and 4-byte CRC). Parsing the chunk boundaries with Python: Output:

```python
import struct

with open("seal.png", "rb") as f:
    data = f.read()

idx = 8
while idx  len(data):
        print(f"Extra data at end: {len(data) - idx} bytes at offset {idx}")
        break
    length, ctype = struct.unpack(">I4s", data[idx:idx+8])
    ctype_str = ctype.decode("latin1", errors="replace")
    print(f"Chunk {ctype_str} (length {length}) at offset {idx}")
    idx += 8 + length + 4
    if ctype_str == "IEND":
        break

if idx < len(data):
    print(f"Trailing data beyond IEND: {len(data) - idx} bytes starting at offset {idx}")
    print("Header bytes:", data[idx:idx+16])
```

**Expected:** Chunk IHDR (length 13) at offset 8
Chunk IDAT (length 6993) at offset 33
Chunk IEND (length 0) at offset 7038
Trailing data beyond IEND: 450 bytes starting at offset 7050
Header bytes: b'PK\x03\x04\x14\x00\x00\x00\x08\x00...'

### exploitation: Recovered Imperial Proclamation

Extracting the embedded imperial_proclamation.txt:

**Expected:** IMPERIAL WAR PROCLAMATION (KITET AWAJ)
Issued by His Imperial Majesty Atse Menelik II, King of Kings of Ethiopia:
Courier Verification ID: 6a3e8d11e6dcc2e51f4e806f

An enemy has come from across the sea to subvert our country and destroy our faith.
He has begun to encroach on our borders. Now, rise up and defend your heritage!

Royal Order Clearance Flag:
[REDACTED]

## Lessons Learned

- PNG Overlay / Append Steganography: Standard image viewers cease decoding upon encountering the IEND chunk.
- Any payload appended past this boundary remains untouched and invisible during normal rendering.
- Chunk Boundary Verification: Verifying the file size against the byte offsets calculated by chunk lengths (8 + length + 4) quickly highlights overlay payloads.
- Magic Byte Identification: Identifying the PK\x03\x04 signature allowed immediate identification of a ZIP container, permitting direct extraction using unzip, binwalk, or Python's zipfile module.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `ADWA CTF/forensics/The Emperor's ማህተም — PNG Structure Carving.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/ADWA%20CTF/forensics/The%20Emperor's%20ማህተም%20—%20PNG%20Structure%20Carving.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
