---
id: gap-crypto-crc32-collision
name: CRC32 collision and bit-flip patching
description: Force a chosen CRC32 by solving the linear influence of a 4-byte patch over GF(2).
category: crypto
triggers: [crc32, crc collision, checksum bypass, bit flip]
tools: [python3]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 76
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-sunset-1-2bf9c3]
references: [skill:crypto-category-overview, skill:challenge-sunset-1-2bf9c3]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [zlib]
---
# CRC32 collision and bit-flip patching

CRC32 is affine over GF(2): flipping a bit in the input flips a fixed set of
output bits. A 4-byte patch gives 32 degrees of freedom, enough to hit any target
CRC.

## Steps

### 1. Solve and patch in one pass

```python
import zlib, pathlib

data = bytearray(pathlib.Path("{attachment}").read_bytes())
target = <target_crc32>
base = bytes(data)

cols = []
for i in range(32):
    probe = bytearray(base)
    probe[-4 + i // 8] ^= 1 << (i % 8)
    cols.append((zlib.crc32(probe) & 0xffffffff) ^ (zlib.crc32(base) & 0xffffffff))

def solve_gf2(cols, rhs):
    rows = []
    for j in range(32):
        mask = 0
        for i in range(32):
            if (cols[i] >> j) & 1:
                mask |= 1 << i
        rows.append(mask | (((rhs >> j) & 1) << 32))
    piv = {}
    for row in rows:
        varmask = row & 0xffffffff
        while varmask:
            p = varmask.bit_length() - 1
            if p in piv:
                row ^= piv[p]; varmask = row & 0xffffffff
            else:
                piv[p] = row; break
        else:
            if (row >> 32) & 1:
                raise ValueError("no solution")
    x = 0
    for p in sorted(piv):  # ascending back-substitution
        row = piv[p]
        val = ((row >> 32) & 1) ^ ((row & x).bit_count() & 1)
        if val:
            x |= 1 << p
    return x

rhs = (zlib.crc32(base) ^ target) & 0xffffffff
x = solve_gf2(cols, rhs)
for i in range(32):
    if (x >> i) & 1:
        data[-4 + i // 8] ^= 1 << (i % 8)

print("target", hex(target), "got", hex(zlib.crc32(bytes(data)) & 0xffffffff))
pathlib.Path("{workspace}/patched.bin").write_bytes(data)
```

### 2. Feed the patched file to the checker

```bash
python3 -c "import zlib,sys; print(hex(zlib.crc32(open('{workspace}/patched.bin','rb').read())&0xffffffff))"
# then run the target with {workspace}/patched.bin
```

## Expected

The printed CRC equals the target and the patched file is accepted.
