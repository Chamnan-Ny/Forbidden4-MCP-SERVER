# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-544F945D455A3DBC`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: stego/38-quietus/solve/solve.py
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/38-quietus/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Unknown
**Difficulty:** 

## Description

38-quietus -- standalone solve.

Keyed by stage 37's flag. Nothing is hidden in the pixels -- the message
is which choice the DEFLATE encoder made at every position where it had
one. The IDAT stream is fixed-Huffman only, so it's parseable by hand
straight out of RFC 1951. At a decision point (a position whose 3 bytes
reoccurred earlier in the window), a length-3 match is bit 1 and a
literal is bit 0; positions with no choice available carry nothing.

This is a second, independent DEFLATE reader -- it doesn't reuse the
challenge's own encoder code, only the public RFC 1951 fixed-Huffman
tables.

Run:  python3 solve.py

## Concept

38-quietus -- standalone solve.

Keyed by stage 37's flag. Nothing is hidden in the pixels -- the message
is which choice the DEFLATE encoder made at every position where it had
one. The IDAT stream is fixed-Huffman only, so it's parseable by hand
straight out of RFC 1951. At a decision point (a position whose 3 bytes
reoccurred earlier in the window), a length-3 match is bit 1 and a
literal is bit 0; positions with no choice available carry nothing.

This is a second, independent DEFLATE reader -- it doesn't reuse the
challenge's own encoder code, only the public RFC 1951 fixed-Huffman
tables.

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

python, numpy

## Phases

### analysis: Review the documented script

38-quietus -- standalone solve.

Keyed by stage 37's flag. Nothing is hidden in the pixels -- the message
is which choice the DEFLATE encoder made at every position where it had
one. The IDAT stream is fixed-Huffman only, so it's parseable by hand
straight out of RFC 1951. At a decision point (a position whose 3 bytes
reoccurred earlier in the window), a length-3 match is bit 1 and a
literal is bit 0; positions with no choice available carry nothing.

This is a second, independent DEFLATE reader -- it doesn't reuse the
challenge's own encoder code, only the public RFC 1951 fixed-Huffman
tables.

Run:  python3 solve.py

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
"""38-quietus -- standalone solve.

Keyed by stage 37's flag. Nothing is hidden in the pixels -- the message
is which choice the DEFLATE encoder made at every position where it had
one. The IDAT stream is fixed-Huffman only, so it's parseable by hand
straight out of RFC 1951. At a decision point (a position whose 3 bytes
reoccurred earlier in the window), a length-3 match is bit 1 and a
literal is bit 0; positions with no choice available carry nothing.

This is a second, independent DEFLATE reader -- it doesn't reuse the
challenge's own encoder code, only the public RFC 1951 fixed-Huffman
tables.

Run:  python3 solve.py  
"""
from __future__ import annotations

import hashlib
import os
import struct
import sys
import zlib

PLATE_MAGIC = b"PL8"
WINDOW = 32768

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
        acc = (acc > 3] >> (self.p & 7)) & 1
        self.p += 1
        return v

    def bits(self, k):
        v = 0
        for s in range(k):
            v |= self.bit()  int:
    if len(sys.argv)  ")
    ship, prev_seal = sys.argv[1], sys.argv[2]
    path = os.path.join(ship, "quietus.png") if os.path.isdir(ship) else ship
    blob_png = open(path, "rb").read()

    assert blob_png[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    off, idat = 8, bytearray()
    while off I", blob_png[off:off + 4])[0]
        typ = blob_png[off + 4:off + 8]
        body = blob_png[off + 8:off + 8 + ln]
        if typ == b"IDAT":
            idat += body
        off += 12 + ln
        if typ == b"IEND":
            break

    zstream = bytes(idat)
    assert zstream[:2] == b"\x78\x01", zstream[:2].hex()
    deflated = zstream[2:-4]

    data, tok_at = inflate_fixed(deflated)
    assert zlib.decompress(zstream) == data, "hand parse disagrees with zlib"

    prev = prev_occurrence(data)
    n = len(data)
    bits, i = [], 0
    while i = 0 and (i - prev[i]) <= WINDOW
        if avail:
            bits.append(kind)
            if kind == 1:
                ln, d = v
                i += 3
            else:
                i += 1
        else:
            i += 1

    raw = bytes_of(bits)
    clear = xs(K(prev_seal), raw[:288])
    payload = unplate(clear)
    if payload is None:
        raise SystemExit("PLATE did not verify -- wrong previous flag?")

    print("flag:", payload.decode())

    # decoys, printed as found
    try:
        from PIL import Image
        import numpy as np
        im = Image.open(path)
        pix = np.asarray(im)
        lsb = bytes_of((pix & 1).reshape(-1).tolist())
        d1 = lsb[:lsb.index(b"\x00")].decode("latin-1")
        print("decoy (bitplane 0):", repr(d1))
        print("decoy (tEXt Comment):", im.text.get("Comment"))
    except Exception as e:
        print("decoy printout skipped:", e)

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `stego/38-quietus/solve/solve.py`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/38-quietus/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
