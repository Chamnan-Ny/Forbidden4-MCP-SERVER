# recover live nonce

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CEDAE39791D1D950`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: crypto/Reduce, Reuse, Recycle/output/support/recover_live_nonce.py
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Reduce,%20Reuse,%20Recycle/output/support/recover_live_nonce.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

Recover the 16-byte GCM nonce from captured 48/49/50-byte tags.

## Concept

Recover the 16-byte GCM nonce from captured 48/49/50-byte tags.

## Objective

Use the documented recover live nonce script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- recover live nonce
- crypto
- Python

## Tools

python, pycryptodome

## Phases

### analysis: Review the documented script

Recover the 16-byte GCM nonce from captured 48/49/50-byte tags.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: recover live nonce

Run the documented recover live nonce script with challenge-specific values.

```python
#!/usr/bin/env python3
"""Recover the 16-byte GCM nonce from captured 48/49/50-byte tags."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from Crypto.Cipher import AES

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import experimental_sat_solver as rrr

def inc32(block: bytes, amount: int) -> bytes:
    return block[:12] + ((int.from_bytes(block[12:], "big") + amount) & 0xFFFFFFFF).to_bytes(4, "big")

def recover_nonce(key: bytes, h: int, tags: list[bytes]) -> tuple[bytes, bytes, int]:
    plaintexts = [char.encode() + rrr.FIXED + key.hex().encode() for char in rrr.PROBE_CHARS]
    if [len(plaintexts[i]) for i in (3, 4, 5)] != [48, 49, 50]:
        raise AssertionError("probe lengths changed")
    y48, y49, y50 = [
        int.from_bytes(tags[i], "big") ^ rrr.ghash_ciphertext_shape(plaintexts[i], h)
        for i in (3, 4, 5)
    ]
    h2 = rrr.gf_mul(h, h)
    inverse_h2 = rrr.gf_pow(h2, (1 50 transition reveals byte 1 of the fourth CTR block.
    second_block = rrr.gf_mul(y49 ^ y50, inverse_h2).to_bytes(16, "big")
    if second_block[:1] != b"\0" or second_block[2:] != bytes(14):
        raise ValueError(f"unexpected 49/50 stream delta shape: {second_block.hex()}")
    fourth_byte_1 = second_block[1]

    # Y48 = M + E1*H^4 + E2*H^3 + E3*H^2
    # Y49 = M + E1*H^5 + E2*H^4 + E3*H^3 + trunc1(E4)*H^2
    # Hence Y49 + H*Y48 = (1+H)M + trunc1(E4)*H^2.
    z = y49 ^ rrr.gf_mul(y48, h)
    denominator = rrr.FIELD_ONE ^ h
    if denominator == 0:
        raise ValueError("degenerate H=1 instance")
    inverse_denominator = rrr.gf_pow(denominator, (1  None:
    data = json.loads((HERE / "live-session.json").read_text())
    key = bytes.fromhex(data["key0"])
    h = int(data["H"], 16)
    tags = [bytes.fromhex(item) for item in data["full"]]
    nonce, j0, byte1 = recover_nonce(key, h, tags)
    print(json.dumps({"key1": nonce.hex(), "J0": j0.hex(), "E4_byte1": byte1}, indent=2))

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `crypto/Reduce, Reuse, Recycle/output/support/recover_live_nonce.py`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/crypto/Reduce,%20Reuse,%20Recycle/output/support/recover_live_nonce.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
