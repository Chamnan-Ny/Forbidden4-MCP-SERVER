# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C75B047FEEEBD1AC`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: stego/33-moire/solve/solve.py
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/33-moire/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

33-moire -- standalone solve.

Keyed by stage 32's flag. The channel is a 4x4-cell halftone: a cell's ink
weight (popcount) is always honoured, but for weights 5..11 there are two
extra arrangements of the same weight beyond the canonical dither pattern
-- those two arrangements ("A" and "B") are the carrier, one meaning bit 0
and the other bit 1. The pattern book itself is rederived here from first
principles (it's a pure function of the halftone's own void-and-cluster
energy ranking -- no external table needed), so nothing here depends on
private build state.

Run:  python3 solve.py

## Concept

33-moire -- standalone solve.

Keyed by stage 32's flag. The channel is a 4x4-cell halftone: a cell's ink
weight (popcount) is always honoured, but for weights 5..11 there are two
extra arrangements of the same weight beyond the canonical dither pattern
-- those two arrangements ("A" and "B") are the carrier, one meaning bit 0
and the other bit 1. The pattern book itself is rederived here from first
principles (it's a pure function of the halftone's own void-and-cluster
energy ranking -- no external table needed), so nothing here depends on
private build state.

Run:  python3 solve.py

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- steganography
- Python

## Tools

netcat, python, numpy

## Phases

### analysis: Review the documented script

33-moire -- standalone solve.

Keyed by stage 32's flag. The channel is a 4x4-cell halftone: a cell's ink
weight (popcount) is always honoured, but for weights 5..11 there are two
extra arrangements of the same weight beyond the canonical dither pattern
-- those two arrangements ("A" and "B") are the carrier, one meaning bit 0
and the other bit 1. The pattern book itself is rederived here from first
principles (it's a pure function of the halftone's own void-and-cluster
energy ranking -- no external table needed), so nothing here depends on
private build state.

Run:  python3 solve.py

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
"""33-moire -- standalone solve.

Keyed by stage 32's flag. The channel is a 4x4-cell halftone: a cell's ink
weight (popcount) is always honoured, but for weights 5..11 there are two
extra arrangements of the same weight beyond the canonical dither pattern
-- those two arrangements ("A" and "B") are the carrier, one meaning bit 0
and the other bit 1. The pattern book itself is rederived here from first
principles (it's a pure function of the halftone's own void-and-cluster
energy ranking -- no external table needed), so nothing here depends on
private build state.

Run:  python3 solve.py  
"""
from __future__ import annotations

import hashlib
import itertools
import os
import struct
import sys
import zlib

import numpy as np
from PIL import Image

PLATE_MAGIC = b"PL8"

# ---------------------------------------------------------------- key schedule
def K(flag: str) -> bytes:
    return hashlib.sha256(flag.encode()).digest()

def stream(k: bytes, n: int) -> bytes:
    out, c = b"", 0
    while len(out) I", c)).digest()
        c += 1
    return out[:n]

def xs(k: bytes, data: bytes) -> bytes:
    ks = stream(k, len(data))
    return bytes(a ^ b for a, b in zip(data, ks))

def unplate(buf: bytes):
    if len(buf)  bytes:
    out = bytearray()
    acc = cnt = 0
    for b in bits:
        acc = (acc  int:
    m = 0
    for p in positions:
        m |= 1  int:
    pts = [p for p in range(NPOS) if (mask >> p) & 1]
    e = 0
    for i in range(len(pts)):
        ri, ci = divmod(pts[i], CELL)
        for j in range(i + 1, len(pts)):
            rj, cj = divmod(pts[j], CELL)
            dr = min((ri - rj) % CELL, (rj - ri) % CELL)
            dc = min((ci - cj) % CELL, (cj - ci) % CELL)
            e += _KERNEL[dr * dr + dc * dc]
    return e

def ranked(k: int):
    cands = sorted((energy(mask_of(c)), mask_of(c))
                   for c in itertools.combinations(range(NPOS), k))
    return [m for _, m in cands]

def pattern_book():
    book = {}
    for k in range(NPOS + 1):
        c = mask_of(ORDER[:k])
        a = b = None
        if CARRIER_LO  int:
    if len(sys.argv)  ")
    ship, prev_seal = sys.argv[1], sys.argv[2]
    path = os.path.join(ship, "moire.png") if os.path.isdir(ship) else ship

    im = Image.open(path)
    assert im.mode == "1", "expected a 1-bit halftone, got mode %r" % im.mode
    W, H = im.size
    arr = np.asarray(im)
    ink = ~(arr if arr.dtype == bool else arr > 0)   # True where the paper is black
    NC, NR = W // CELL, H // CELL
    assert NC * CELL == W and NR * CELL == H

    cells = ink.reshape(NR, CELL, NC, CELL).transpose(0, 2, 1, 3)
    weight = (1 = CARRIER_LO) & (kpc <= CARRIER_HI)
    n_carrier = int(carrier.sum())

    bits = []
    for r, c in serpentine(NR, NC):
        if not carrier[r, c]:
            continue
        m = int(mask[r, c])
        if m not in bit_of_mask:
            raise SystemExit(f"cell ({r},{c}) weight {kpc[r, c]} matches neither A nor B")
        bits.append(bit_of_mask[m])

    raw = bytes_of(bits)
    clear = xs(K(prev_seal), raw)
    payload = unplate(clear)
    if payload is None:
        raise SystemExit("no PLATE under the stage-32 key stream -- wrong previous flag?")

    flag, _, share = payload.partition(b"\x1f")
    print(f"carrier cells: {n_carrier} of {NR * NC} ({100.0 * n_carrier / (NR * NC):.1f}%)")
    print("flag  :", flag.decode())
    print("share :", share.hex(), "(share 3 of 6)")

    print("decoy (tEXt Comment):", repr(im.text.get("Comment")))
    blob = open(path, "rb").read()
    tail = blob[blob.rindex(b"IEND") + 8:]
    if tail:
        print("decoy (trailer after IEND):", tail.decode("ascii", "replace").strip())

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `stego/33-moire/solve/solve.py`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/33-moire/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
