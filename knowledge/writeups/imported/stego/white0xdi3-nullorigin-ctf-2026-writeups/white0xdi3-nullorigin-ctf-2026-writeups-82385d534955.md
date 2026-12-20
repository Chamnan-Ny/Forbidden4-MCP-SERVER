# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AEDFB9BB18783FB4`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: stego/34-undertone/solve/solve.py
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/34-undertone/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Unknown
**Difficulty:** 

## Description

34-undertone -- standalone solve.

Keyed by stage 33's flag. The real channel is direct-sequence spread
spectrum on undertone.wav's LEFT channel: each payload bit is spread over
a chunk of samples by a +-1 chip sequence taken from the key-schedule
stream, recovered by correlating and taking the sign. The chip length
isn't published anywhere -- linetest.wav is a calibration file with a
PUBLISHED key (SHA-256("LINE TEST")) and PUBLISHED plaintext, so the chip
length is found by sweeping candidates against it and checking which one
decodes to a valid container. That's a derivation, not a shortcut: it only
uses public information from the calibration file.

Run:  python3 solve.py

## Concept

34-undertone -- standalone solve.

Keyed by stage 33's flag. The real channel is direct-sequence spread
spectrum on undertone.wav's LEFT channel: each payload bit is spread over
a chunk of samples by a +-1 chip sequence taken from the key-schedule
stream, recovered by correlating and taking the sign. The chip length
isn't published anywhere -- linetest.wav is a calibration file with a
PUBLISHED key (SHA-256("LINE TEST")) and PUBLISHED plaintext, so the chip
length is found by sweeping candidates against it and checking which one
decodes to a valid container. That's a derivation, not a shortcut: it only
uses public information from the calibration file.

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

python, file, numpy

## Phases

### analysis: Review the documented script

34-undertone -- standalone solve.

Keyed by stage 33's flag. The real channel is direct-sequence spread
spectrum on undertone.wav's LEFT channel: each payload bit is spread over
a chunk of samples by a +-1 chip sequence taken from the key-schedule
stream, recovered by correlating and taking the sign. The chip length
isn't published anywhere -- linetest.wav is a calibration file with a
PUBLISHED key (SHA-256("LINE TEST")) and PUBLISHED plaintext, so the chip
length is found by sweeping candidates against it and checking which one
decodes to a valid container. That's a derivation, not a shortcut: it only
uses public information from the calibration file.

Run:  python3 solve.py

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
"""34-undertone -- standalone solve.

Keyed by stage 33's flag. The real channel is direct-sequence spread
spectrum on undertone.wav's LEFT channel: each payload bit is spread over
a chunk of samples by a +-1 chip sequence taken from the key-schedule
stream, recovered by correlating and taking the sign. The chip length
isn't published anywhere -- linetest.wav is a calibration file with a
PUBLISHED key (SHA-256("LINE TEST")) and PUBLISHED plaintext, so the chip
length is found by sweeping candidates against it and checking which one
decodes to a valid container. That's a derivation, not a shortcut: it only
uses public information from the calibration file.

Run:  python3 solve.py  
"""
from __future__ import annotations

import hashlib
import os
import struct
import sys
import wave
import zlib

import numpy as np

PLATE_MAGIC = b"PL8"

def K(flag: str) -> bytes:
    return hashlib.sha256(flag.encode()).digest()

def stream(k: bytes, n: int) -> bytes:
    out, c = b"", 0
    while len(out) I", c)).digest()
        c += 1
    return out[:n]

def unplate(buf: bytes):
    if len(buf)  0).astype(np.uint8)).tobytes()

def recover(left, key, chunk, cap_bits=None):
    """Header-first: 80 bits give PL8 + version + length, which gives the rest."""
    cap = cap_bits if cap_bits else (len(left) // chunk)
    if cap  cap:
        return None
    return bits_to_bytes(correlate(left, key, total * 8, chunk, pn))

def sweep_chunk(left, key, candidates=(256, 512, 1024, 2048, 4096, 8192)):
    for c in candidates:
        p = recover(left, key, c)
        got = unplate(p) if p else None
        if got is not None:
            return c, got
    return None, None

def lsb_read(ch, nbytes=96):
    bits = (ch[:nbytes * 8].astype(np.uint16) & 1).astype(np.uint8)
    raw = np.packbits(bits).tobytes()
    return raw.split(b"\x00")[0]

def main() -> int:
    if len(sys.argv)  ")
    ship, prev_seal = sys.argv[1], sys.argv[2]
    undertone_path = os.path.join(ship, "undertone.wav")
    linetest_path = os.path.join(ship, "linetest.wav")

    sr, LL, a_l = read_wav_left(linetest_path)
    print(f"linetest.wav: {sr} Hz, {a_l.shape[1]} ch")

    # --- A: calibration -- sweep the chip length against the published
    # key and plaintext, since neither the encoder nor the chip length
    # is published anywhere else on the chain
    kcal = K("LINE TEST")
    chunk, cal_payload = sweep_chunk(LL, kcal)
    if chunk is None:
        raise SystemExit("could not recover the calibration payload by sweeping chip lengths")
    print(f"chip length recovered by sweep: {chunk}  (calibration payload: {cal_payload!r})")

    # --- B: the real payload, keyed by the previous stage's flag -----------
    sr2, UL, a_w = read_wav_left(undertone_path)
    key = K(prev_seal)
    p_real = recover(UL, key, chunk)
    if p_real is None:
        raise SystemExit("no PLATE header recovered from undertone.wav -- wrong previous flag?")
    payload = unplate(p_real)
    if payload is None:
        raise SystemExit("PLATE header found but CRC/container did not verify")
    flag, share = payload.split(b"\x1f")
    print("flag  :", flag.decode())
    print("share :", share.hex(), "(share 4 of 6)")

    # --- decoys on the RIGHT channel, printed as found ----------------------
    UR = a_w[:, 1]
    lsb = lsb_read(UR)
    print("decoy (right-channel sample LSB):", repr(lsb.decode("ascii", "replace")))

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `stego/34-undertone/solve/solve.py`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/34-undertone/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
