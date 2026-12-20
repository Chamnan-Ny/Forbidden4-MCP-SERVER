# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8165BE2E369F0DAA`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: stego/32-safelight/solve/solve.py
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/32-safelight/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Unknown
**Difficulty:** 

## Description

32-safelight -- standalone solve.

Keyed by stage 31's flag. Recovers the works entry from the magnitude-1
class of the (print + negative - 255) residual, read row-major, XORed with
the chain's key-schedule stream.

Run:  python3 solve.py

## Concept

32-safelight -- standalone solve.

Keyed by stage 31's flag. Recovers the works entry from the magnitude-1
class of the (print + negative - 255) residual, read row-major, XORed with
the chain's key-schedule stream.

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

32-safelight -- standalone solve.

Keyed by stage 31's flag. Recovers the works entry from the magnitude-1
class of the (print + negative - 255) residual, read row-major, XORed with
the chain's key-schedule stream.

Run:  python3 solve.py

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
"""32-safelight -- standalone solve.

Keyed by stage 31's flag. Recovers the works entry from the magnitude-1
class of the (print + negative - 255) residual, read row-major, XORed with
the chain's key-schedule stream.

Run:  python3 solve.py  
"""
from __future__ import annotations

import hashlib
import os
import struct
import sys
import zlib

import numpy as np
from PIL import Image

PLATE_MAGIC = b"PL8"

def K(flag: str) -> bytes:
    return hashlib.sha256(flag.encode()).digest()

def stream(k: bytes, n: int) -> bytes:
    out, c = b"", 0
    while len(out) I", c)).digest()
        c += 1
    return out[:n]

def unplate(buf: bytes):
    if len(buf)  bytes:
    out = bytearray()
    acc = cnt = 0
    for b in bits:
        acc = (acc  int:
    if len(sys.argv)  ")
    ship, prev_seal = sys.argv[1], sys.argv[2]

    pr = np.asarray(Image.open(os.path.join(ship, "print.png")), dtype=np.int16)
    neg = np.asarray(Image.open(os.path.join(ship, "negative.png")), dtype=np.int16)
    assert pr.shape == neg.shape

    resid = pr + neg - 255
    vals, cnt = np.unique(resid, return_counts=True)
    hist = dict(zip(vals.tolist(), cnt.tolist()))
    assert set(vals.tolist()) <= {-1, 0, 1, 3}, hist
    print("residual histogram:", hist)

    decoy = resid == 3
    data = np.abs(resid) == 1
    assert not np.any(decoy & data), "decoy pixels leaked into the data channel"
    assert data.sum() % 8 == 0, data.sum()

    # data channel is read row-major; boolean indexing of a row-major array
    # already visits pixels in that order
    bits = (resid[data] == 1).astype(np.uint8)
    blob = bytes_of(bits.tolist())
    clear = bytes(a ^ b for a, b in zip(blob, stream(K(prev_seal), len(blob))))
    pay = unplate(clear)
    if pay is None:
        raise SystemExit("PLATE did not verify -- wrong previous flag?")

    flag, share = pay.split(b"\x1f", 1)
    print("carrier bits:", int(data.sum()))
    print("flag  :", flag.decode())
    print("share :", share.hex(), "(share 2 of 6)")

    # decoys, printed as found -- not asserted against any stored answer
    lsb = (pr & 1).astype(np.uint8)
    lsb_bytes = bytes_of(lsb.reshape(-1).tolist())
    assert flag not in lsb_bytes, "bitplane 0 should not leak the real flag"
    print("sanity: real flag not present verbatim in bitplane 0  OK")

    txt = Image.open(os.path.join(ship, "print.png")).text
    print("decoy (tEXt Comment):", repr(txt.get("Comment")))
    print("decoy (bitplane 0, amplified +3 class): see the writeup for the glyph render")

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

35-pentimento -- standalone solve.

Keyed by stage 34's flag. Every frame carries its own 256-entry LOCAL
colour table. Canonical order is ascending by (R

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
"""35-pentimento -- standalone solve.

Keyed by stage 34's flag. Every frame carries its own 256-entry LOCAL
colour table. Canonical order is ascending by (R 
"""
from __future__ import annotations

import os
import struct
import sys
import zlib

import numpy as np

PLATE_MAGIC = b"PL8"

def K(flag: str):
    import hashlib
    return hashlib.sha256(flag.encode()).digest()

def stream(k: bytes, n: int) -> bytes:
    import hashlib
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
        acc = (acc > 3] >> (pos & 7)) & 1)  int:
    if len(sys.argv)  ")
    ship, prev_seal = sys.argv[1], sys.argv[2]
    path = os.path.join(ship, "pentimento.gif") if os.path.isdir(ship) else ship
    blob = open(path, "rb").read()

    g = parse_gif(blob)
    frames = g["frames"]
    print(f"{len(frames)} frames, {g['w']}x{g['h']}")

    bits = []
    for f in frames:
        lct = f["lct"]
        if len(set(lct)) != 256:
            raise SystemExit("frame has duplicate colours")
        canon = sorted(lct, key=lambda c: (c[0] << 16) | (c[1] << 8) | c[2])
        for j in range(128):
            pair = (lct[2 * j], lct[2 * j + 1])
            ca, cb = canon[2 * j], canon[2 * j + 1]
            if pair == (ca, cb):
                bits.append(0)
            elif pair == (cb, ca):
                bits.append(1)
            else:
                raise SystemExit(f"pair {j} is not its canonical pair")

    raw = bytes_of(bits)
    clear = xs(K(prev_seal), raw)
    payload = unplate(clear)
    if payload is None:
        raise SystemExit("PLATE did not verify -- wrong previous flag?")
    flag, share = payload.split(b"\x1f")
    print("flag  :", flag.decode())
    print("share :", share.hex(), "(share 5 of 6)")

    # sanity: PIL's own renderer must agree pixel-for-pixel, proving the
    # table-order permutation never touched the visible picture
    try:
        from PIL import Image
        own = np.stack([np.asarray(f["lct"], dtype=np.uint8)[f["idx"]] for f in frames])
        im = Image.open(path)
        agree = all(np.array_equal(np.asarray(im.seek(i) or im.convert("RGB")), own[i])
                    for i in range(len(frames)))
        print("sanity: PIL's render matches our own parse, pixel for pixel:", agree)
    except Exception as e:
        print("sanity check skipped:", e)

    # decoys, printed as found
    delays = [f["gce"]["delay"] for f in frames]
    try:
        print("decoy (frame delays as ASCII):", bytes(delays).decode("ascii", "replace"))
    except Exception:
        pass
    for before, text in g["comments"]:
        print(f"decoy (comment before frame {before + 1}):", repr(text))

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `stego/32-safelight/solve/solve.py`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/32-safelight/solve/solve.py
- Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/35-pentimento/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
