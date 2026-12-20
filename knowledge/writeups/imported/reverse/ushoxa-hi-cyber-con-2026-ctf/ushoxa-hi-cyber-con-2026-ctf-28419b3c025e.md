# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-17B3FB4CCC806E73`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Reverse Engineering/Signal Lock/solve/solve.py
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Reverse%20Engineering/Signal%20Lock/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

Signal Lock - recover the token accepted by signal_lock:verify/1 and decrypt the flag offline.
usage: python3 solve.py signal_lock.beam
 - .beam is gzip-compressed -> FOR1/BEAM IFF container
 - verify(>) accepts iff transform(N) == 12675316763487955908
 - transform = xor C1 -> *C2 mod 2^64 -> rotl 29 -> +C3 mod 2^64 (all bijections -> invert)
 - unlock(N) = 48-byte literal XOR sha256-based keystream

## Concept

Signal Lock - recover the token accepted by signal_lock:verify/1 and decrypt the flag offline.
usage: python3 solve.py signal_lock.beam
 - .beam is gzip-compressed -> FOR1/BEAM IFF container
 - verify(>) accepts iff transform(N) == 12675316763487955908
 - transform = xor C1 -> *C2 mod 2^64 -> rotl 29 -> +C3 mod 2^64 (all bijections -> invert)
 - unlock(N) = 48-byte literal XOR sha256-based keystream

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- reverse_engineering
- Python

## Tools

python

## Phases

### analysis: Review the documented script

Signal Lock - recover the token accepted by signal_lock:verify/1 and decrypt the flag offline.
usage: python3 solve.py signal_lock.beam
 - .beam is gzip-compressed -> FOR1/BEAM IFF container
 - verify(>) accepts iff transform(N) == 12675316763487955908
 - transform = xor C1 -> *C2 mod 2^64 -> rotl 29 -> +C3 mod 2^64 (all bijections -> invert)
 - unlock(N) = 48-byte literal XOR sha256-based keystream

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
"""Signal Lock - recover the token accepted by signal_lock:verify/1 and decrypt the flag offline.
usage: python3 solve.py signal_lock.beam
 - .beam is gzip-compressed -> FOR1/BEAM IFF container
 - verify(>) accepts iff transform(N) == 12675316763487955908
 - transform = xor C1 -> *C2 mod 2^64 -> rotl 29 -> +C3 mod 2^64 (all bijections -> invert)
 - unlock(N) = 48-byte literal XOR sha256-based keystream
"""
import gzip, hashlib, struct, sys, zlib, itertools

data = open(sys.argv[1], "rb").read()
if data[:2] == b"\x1f\x8b":
    data = gzip.decompress(data)
assert data[:4] == b"FOR1" and data[8:12] == b"BEAM"
chunks, off = {}, 12
while off I", data[off + 4:off + 8])[0]
    chunks[name] = data[off + 8:off + 8 + size]
    off = (off + 8 + size + 3) & ~3
print("chunks:", [c.decode() for c in chunks])

# atoms
b = chunks[b"AtU8"]; n = struct.unpack(">I", b[:4])[0]; p = 4; atoms = []
for _ in range(n):
    ln = b[p]; atoms.append(b[p + 1:p + 1 + ln].decode()); p += 1 + ln
print("atoms:", atoms)

# literal table (zlib) -> 48-byte cipher binary
raw = zlib.decompress(chunks[b"LitT"][4:]); n = struct.unpack(">I", raw[:4])[0]; p = 4; lits = []
for _ in range(n):
    sz = struct.unpack(">I", raw[p:p + 4])[0]; lits.append(raw[p + 4:p + 4 + sz]); p += 4 + sz
cipher = None
for t in lits:
    if t[:2] == b"\x83m":                       # external term format: BINARY_EXT
        L = struct.unpack(">I", t[2:6])[0]; cipher = t[6:6 + L]
print("cipher literal (%d bytes): %s" % (len(cipher), cipher.hex()))

# ---- invert transform -------------------------------------------------------
M = 1 > (64 - r))) & (M - 1)
def transform(x):
    return (rotl((x ^ C1) * C2 % M, 29) + C3) % M
N = (rotl((T - C3) % M, 64 - 29) * pow(C2, -1, M) % M) ^ C1
token = <REDACTED_SECRET>, "big")
assert transform(N) == T
print("N = %#018x  token = %r" % (N, token))

# ---- unlock: keystream built from sha256 blocks seeded by the token -------------------
def ks_variants(seed):
    for ctr_fmt in (lambda i: bytes([i]), lambda i: i.to_bytes(4, "big"), lambda i: i.to_bytes(8, "big"),
                    lambda i: str(i).encode()):
        for start in (0, 1):
            for order in ("seed|ctr", "ctr|seed"):
                ks = b""
                for i in itertools.count(start):
                    c = ctr_fmt(i)
                    ks += hashlib.sha256(seed + c if order == "seed|ctr" else c + seed).digest()
                    if len(ks) >= len(cipher): break
                yield ks
    h = hashlib.sha256(seed).digest(); ks = h                 # hash chain
    while len(ks) >)." % token.decode())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Reverse Engineering/Signal Lock/solve/solve.py`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Reverse%20Engineering/Signal%20Lock/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
