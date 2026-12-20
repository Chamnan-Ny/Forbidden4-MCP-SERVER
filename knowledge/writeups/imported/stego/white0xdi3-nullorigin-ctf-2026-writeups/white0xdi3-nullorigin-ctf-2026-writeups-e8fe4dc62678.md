# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF954ADEA6555135`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: stego/31-driftwood/solve/solve.py
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/31-driftwood/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Unknown
**Difficulty:** 

## Description

31-driftwood -- standalone solve.

Unkeyed entry point of the stego chain. Recovers the works entry from the
alpha plane's LSB, read column-major, and pulls out the flag and the first
of the six mordant shares. Also demonstrates the three decoys and confirms
each one sits outside a valid container.

Run:  python3 solve.py

## Concept

31-driftwood -- standalone solve.

Unkeyed entry point of the stego chain. Recovers the works entry from the
alpha plane's LSB, read column-major, and pulls out the flag and the first
of the six mordant shares. Also demonstrates the three decoys and confirms
each one sits outside a valid container.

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

31-driftwood -- standalone solve.

Unkeyed entry point of the stego chain. Recovers the works entry from the
alpha plane's LSB, read column-major, and pulls out the flag and the first
of the six mordant shares. Also demonstrates the three decoys and confirms
each one sits outside a valid container.

Run:  python3 solve.py

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
"""31-driftwood -- standalone solve.

Unkeyed entry point of the stego chain. Recovers the works entry from the
alpha plane's LSB, read column-major, and pulls out the flag and the first
of the six mordant shares. Also demonstrates the three decoys and confirms
each one sits outside a valid container.

Run:  python3 solve.py 
"""
from __future__ import annotations

import io
import os
import struct
import sys
import zipfile
import zlib

import numpy as np
from PIL import Image

PLATE_MAGIC = b"PL8"

def unplate(buf: bytes):
    if len(buf)  bytes:
    out = bytearray()
    acc = cnt = 0
    for b in bits:
        acc = (acc  int:
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    png_path = os.path.join(path, "driftwood.png") if os.path.isdir(path) else path

    im = Image.open(png_path)
    assert im.mode == "RGBA", im.mode
    a = np.asarray(im)
    H, W = a.shape[:2]

    # --- real channel: alpha plane, COLUMN-major, first 2048 bits ----------
    al = a[:, :, 3]
    bits = [int(al[y, x] & 1) for x in range(W) for y in range(H)][:8 * 256]
    payload = unplate(bytes_of(bits))
    if payload is None:
        raise SystemExit("no works entry in the alpha plane (column-major)")
    flag, share = payload.split(b"\x1f")
    print("flag  :", flag.decode())
    print("share :", share.hex(), "(share 1 of 6, needed by stage 37)")

    # --- sanity: the row-major read of the same plane must NOT validate ----
    rm = [int(al[y, x] & 1) for y in range(H) for x in range(W)][:8 * 256]
    assert unplate(bytes_of(rm)) is None, "row-major should not validate"
    print("sanity: row-major read of the same plane does not unplate  OK")

    # --- decoys: none of the three sits inside a valid works entry ---------
    r = a[:, :, 0]
    d1_bytes = bytes_of([int(r[y, x] & 1) for y in range(H) for x in range(W)][:8 * 64])
    d1 = d1_bytes.split(b"\x00")[0].decode("ascii", "ignore")
    d1_full = bytes_of([int(r[y, x] & 1) for y in range(H) for x in range(W)][:8 * 256])
    assert unplate(d1_full) is None, "red-plane decoy should not be a valid works entry"
    print("decoy 1 (red plane, row-major, no container):", repr(d1))

    print("decoy 2 (PNG tEXt Comment, no container):", repr(im.text.get("Comment")))

    blob = open(png_path, "rb").read()
    z = zipfile.ZipFile(io.BytesIO(blob[blob.index(b"PK\x03\x04"):]))
    d3 = z.read("shingle.txt").decode()
    print("decoy 3 (appended ZIP, shingle.txt, no container):", repr(d3.strip()))

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `stego/31-driftwood/solve/solve.py`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/31-driftwood/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
