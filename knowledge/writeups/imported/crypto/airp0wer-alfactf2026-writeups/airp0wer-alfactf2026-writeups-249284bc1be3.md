# decode xor blobs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C9D4019E76BF2530`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: sealed/solve/decode_xor_blobs.py
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/sealed/solve/decode_xor_blobs.py
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

Decode all XOR-obfuscated MG/info blobs in the binary.

Format per func.100004000 reverse:
    [0..8]   length (uint64 LE)
    [8..16]  capacity (uint64 LE) — usually = length
    [16..]   xor stream, length bytes, key cycling [0x42, 0x13, 0x77, 0x25]

Goal: confirm names of MG-keys read in readNetworkComponents at 0x100025720 / 0x100025920.

## Concept

Decode all XOR-obfuscated MG/info blobs in the binary.

Format per func.100004000 reverse:
    [0..8]   length (uint64 LE)
    [8..16]  capacity (uint64 LE) — usually = length
    [16..]   xor stream, length bytes, key cycling [0x42, 0x13, 0x77, 0x25]

Goal: confirm names of MG-keys read in readNetworkComponents at 0x100025720 / 0x100025920.

## Objective

Use the documented decode xor blobs script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- decode xor blobs
- crypto
- Python

## Tools

python, strings, file

## Phases

### analysis: Review the documented script

Decode all XOR-obfuscated MG/info blobs in the binary.

Format per func.100004000 reverse:
    [0..8]   length (uint64 LE)
    [8..16]  capacity (uint64 LE) — usually = length
    [16..]   xor stream, length bytes, key cycling [0x42, 0x13, 0x77, 0x25]

Goal: confirm names of MG-keys read in readNetworkComponents at 0x100025720 / 0x100025920.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: decode xor blobs

Run the documented decode xor blobs script with challenge-specific values.

```python
#!/usr/bin/env python3
"""Decode all XOR-obfuscated MG/info blobs in the binary.

Format per func.100004000 reverse:
    [0..8]   length (uint64 LE)
    [8..16]  capacity (uint64 LE) — usually = length
    [16..]   xor stream, length bytes, key cycling [0x42, 0x13, 0x77, 0x25]

Goal: confirm names of MG-keys read in readNetworkComponents at 0x100025720 / 0x100025920.
"""

from pathlib import Path

BIN = Path(
    "tasks-2026/sealed/artifacts/dump/private/var/containers/Bundle/"
    "Application/28D38E49-69CE-47B1-A7E5-77356FEE2842/DeviceVault.app/DeviceVault"
)
data = BIN.read_bytes()
KEY = bytes([0x42, 0x13, 0x77, 0x25])

# Mach-O __DATA segment file offset = VA - 0x100000000 (no-PIE base for these binaries)
# But this binary is probably PIE; let's check by scanning. The ".v1com..."-style addresses
# are in VA space starting at 0x100000000. For Mach-O ARM64 with __DATA at 0x100020000+,
# file offset = VA - vmaddr_of_TEXT (typically 0x100000000) + filebase.
# The simplest check: search for any XOR-style blob signature anywhere by scanning
# 16-byte aligned headers where uint64 length matches reasonable string size.

def try_decode_at(file_off: int, label: str = ""):
    if file_off + 16 > len(data):
        return None
    n = int.from_bytes(data[file_off : file_off + 8], "little")
    cap = int.from_bytes(data[file_off + 8 : file_off + 16], "little")
    if not (1  file_off = VA - 0x100000000
VAS_TO_TRY = [
    0x100025720,
    0x100025920,
    0x1000175d0,  # mentioned in NOTES.md
    0x100025220,  # adjacent guesses
    0x100025320,
    0x100025420,
    0x100025520,
    0x100025620,
    0x100025820,
    0x100025a20,
    # from 100008998 path — adrp x0, 0x100025000; add x0, x0, 0x720 = 0x100025720 ✓ confirmed in dv-fn-8838.txt
]

# Determine the actual VA→file map: read Mach-O LC_SEGMENT_64 commands
import struct

def parse_macho_segments():
    magic = struct.unpack(" {decoded!r}")
print()

# Brute scan: find ALL valid XOR blobs in __DATA / __DATA_CONST
print("== Brute scan __DATA segments for XOR-decodable strings ==")
for name, vmaddr, vmsize, fileoff in segs:
    if "DATA" not in name:
        continue
    for off in range(fileoff, fileoff + vmsize - 16, 8):
        decoded = try_decode_at(off)
        if decoded:
            va = vmaddr + (off - fileoff)
            print(f"  VA {va:#010x} ({name}): {decoded!r}")
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `sealed/solve/decode_xor_blobs.py`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/sealed/solve/decode_xor_blobs.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
